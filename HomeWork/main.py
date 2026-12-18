"""Сбор и разведочный анализ пяти страниц Hacker News."""

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
from time import sleep
from urllib.parse import urljoin, urlsplit
from urllib.robotparser import RobotFileParser

from bs4 import BeautifulSoup
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import requests
import seaborn as sns

BASE = "https://news.ycombinator.com/"
AGENT = "University-EDA-Course/1.0"
ROOT = Path(__file__).resolve().parent


def extract_number(text):
    match = re.search(r"\d+", text)
    return int(match.group()) if match else None


def parse_page(html, page):
    soup = BeautifulSoup(html, "lxml")
    rows = []
    for item in soup.select("tr.athing"):
        title = item.select_one(".titleline > a")
        if title is None:
            continue
        story_id = item["id"]
        details = item.find_next_sibling("tr")
        metadata = details.select_one(".subtext") if details else None
        url = urljoin(BASE, title["href"])
        domain = urlsplit(url).hostname
        rank = item.select_one(".rank")
        score = metadata.select_one(".score") if metadata else None
        author = metadata.select_one(".hnuser") if metadata else None
        comments = None
        if metadata:
            for link in metadata.select("a"):
                label = link.get_text(" ", strip=True)
                if label == "discuss":
                    comments = 0
                elif re.fullmatch(r"\d+\s+comments?", label):
                    comments = extract_number(label)
        text = title.get_text(" ", strip=True)
        rows.append({
            "story_id": story_id,
            "title": text,
            "domain": domain.removeprefix("www.") if domain else None,
            "points": extract_number(score.get_text()) if score else None,
            "author": author.get_text(strip=True) if author else None,
            "comments": comments,
            "rank": extract_number(rank.get_text()) if rank else None,
            "page": page,
            "title_words": len(text.split()),
            "url": url,
        })
    if not rows:
        raise ValueError(f"На странице {page} карточки Hacker News не найдены")
    return rows


def collect_pages():
    with requests.Session() as session:
        session.headers["User-Agent"] = AGENT
        response = session.get(urljoin(BASE, "robots.txt"), timeout=20)
        response.raise_for_status()
        robots = RobotFileParser()
        robots.parse(response.text.splitlines())
        delay = max(1, robots.crawl_delay(AGENT) or 0)
        for page in range(1, 6):
            url = f"{BASE}?p={page}"
            if not robots.can_fetch(AGENT, url):
                raise PermissionError(f"robots.txt запрещает {url}")
            sleep(delay)
            response = session.get(url, timeout=20)
            response.raise_for_status()
            yield page, response.text


def analyze(data, output):
    numeric = ["points", "comments", "rank", "title_words"]
    missing = pd.DataFrame({"count": data.isna().sum(), "ratio": data.isna().mean()})
    stats = data[numeric].describe().round(3)
    corr = data[numeric].corr(method="spearman")
    domains = data["domain"].value_counts().head(10)
    q1, q3 = data["points"].quantile([0.25, 0.75])
    spread = q3 - q1
    outliers = data.loc[
        (data["points"] < q1 - 1.5 * spread) | (data["points"] > q3 + 1.5 * spread),
        ["title", "points", "url"],
    ]
    stats.to_csv(output / "statistics.csv")
    missing.to_csv(output / "missing.csv")
    corr.to_csv(output / "spearman.csv")
    domains.to_csv(output / "domains.csv")
    outliers.to_csv(output / "outliers.csv", index=False)
    sns.set_theme(style="whitegrid")

    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    sns.histplot(data=data, x="points", bins=20, ax=axes[0, 0])
    axes[0, 0].set(xlabel="Баллы", ylabel="Число публикаций", title="Распределение баллов")
    sns.boxplot(data=data, x="points", ax=axes[0, 1])
    axes[0, 1].set(xlabel="Баллы", title="Баллы и потенциальные выбросы")
    sns.scatterplot(data=data, x="points", y="comments", ax=axes[1, 0])
    axes[1, 0].set(xlabel="Баллы", ylabel="Комментарии", title="Оценки и обсуждения")
    sns.scatterplot(data=data, x="title_words", y="points", ax=axes[1, 1])
    axes[1, 1].set(xlabel="Слов в заголовке", ylabel="Баллы", title="Длина заголовка и баллы")
    fig.tight_layout()
    fig.savefig(output / "distributions.png", dpi=160)
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    domains.sort_values().plot.barh(ax=axes[0])
    axes[0].set(xlabel="Число публикаций", ylabel="Домен", title="Десять самых частых доменов")
    sns.heatmap(corr, annot=True, vmin=-1, vmax=1, cmap="vlag", ax=axes[1])
    axes[1].set_title("Корреляции Спирмена")
    fig.tight_layout()
    fig.savefig(output / "relationships.png", dpi=160)
    plt.close(fig)
    print(f"Записей: {len(data)}. Признаков: {len(data.columns)}.")
    print(f"Баллы / комментарии: {corr.loc['points', 'comments']:.3f}")
    print(f"Длина заголовка / баллы: {corr.loc['title_words', 'points']:.3f}")
    print(f"Потенциальных выбросов по баллам: {len(outliers)}")
    print(f"Самые частые домены:\n{domains.to_string()}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--collect", action="store_true", help="получить свежие страницы")
    mode.add_argument("--html-dir", type=Path, help="разобрать сохранённые пять страниц")
    parser.add_argument("--output", type=Path, default=ROOT / "results")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    dataset = args.output / "dataset.csv"
    numeric_types = {name: "Int64" for name in ("points", "comments", "rank", "page", "title_words")}

    if args.collect or args.html_dir:
        started = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")
        if args.collect:
            pages = collect_pages()
        else:
            pages = (
                (n, (args.html_dir / f"page-{n}.html").read_text(encoding="utf-8"))
                for n in range(1, 6)
            )
            started = (args.html_dir / "collected-at.txt").read_text().strip()
        rows = [row for page, html in pages for row in parse_page(html, page)]
        data = pd.DataFrame(rows).astype(numeric_types)
        duplicate_rows = int(data.duplicated("story_id").sum())
        data = data.drop_duplicates("story_id")
        if len(data) < 100:
            raise ValueError(f"Требуется 100 уникальных публикаций, получено {len(data)}")
        data.to_csv(dataset, index=False)
        metadata = {"source": BASE, "collected_at": started, "pages": 5,
                    "duplicates_removed": duplicate_rows, "records": len(data)}
        (args.output / "source.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    if not dataset.exists():
        parser.error("Сохранённой выборки нет. Запустите с --collect.")
    data = pd.read_csv(dataset, dtype={**numeric_types, "story_id": str})
    analyze(data, args.output)


if __name__ == "__main__":
    main()
