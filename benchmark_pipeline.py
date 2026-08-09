"""
benchmark_pipeline.py

Runs your multi-agent research pipeline across several topics and
collects REAL numbers you can put on your resume:
  - average end-to-end runtime
  - average critic score (out of 10)
  - number of sources searched / characters scraped per run
  - success/failure count

Usage:
    python benchmark_pipeline.py

Requires: pipeline.py, agents.py, tools.py in the same folder,
and a working .env with MISTRAL_API_KEY / TAVILY_API_KEY.
"""

import re
import time
import statistics
import json
from datetime import datetime

from pipeline import run_research_pipeline

# ── Edit this list to topics relevant to your project/demo ──
TEST_TOPICS = [
    "Latest advances in solid-state batteries",
    "Impact of AI on software engineering jobs",
    "Recent breakthroughs in quantum computing",
    "Trends in renewable energy storage",
    "Advances in large language model efficiency",
]

SCORE_PATTERN = re.compile(r"Score:\s*(\d+(?:\.\d+)?)\s*/\s*10")


def extract_score(feedback_text: str):
    """Pull the numeric critic score out of the critic_chain output."""
    match = SCORE_PATTERN.search(feedback_text or "")
    return float(match.group(1)) if match else None


def run_benchmark():
    results = []

    print(f"\nRunning benchmark across {len(TEST_TOPICS)} topics...\n")

    for i, topic in enumerate(TEST_TOPICS, 1):
        print(f"[{i}/{len(TEST_TOPICS)}] Topic: {topic}")
        record = {"topic": topic}

        start = time.time()
        try:
            state = run_research_pipeline(topic)
            elapsed = time.time() - start

            score = extract_score(state.get("feedback", ""))
            scraped_len = len(state.get("scraped_content", "") or "")
            search_len = len(state.get("search_results", "") or "")

            record.update({
                "success": True,
                "elapsed_seconds": round(elapsed, 2),
                "critic_score": score,
                "scraped_chars": scraped_len,
                "search_result_chars": search_len,
            })
            print(f"    done in {elapsed:.1f}s | score: {score}\n")

        except Exception as e:
            elapsed = time.time() - start
            record.update({
                "success": False,
                "elapsed_seconds": round(elapsed, 2),
                "error": str(e),
            })
            print(f"    FAILED after {elapsed:.1f}s: {e}\n")

        results.append(record)

    # ── Aggregate stats ──
    successes = [r for r in results if r["success"]]
    times = [r["elapsed_seconds"] for r in successes]
    scores = [r["critic_score"] for r in successes if r["critic_score"] is not None]

    summary = {
        "run_at": datetime.now().isoformat(timespec="seconds"),
        "total_topics_tested": len(TEST_TOPICS),
        "successful_runs": len(successes),
        "failed_runs": len(results) - len(successes),
        "avg_runtime_seconds": round(statistics.mean(times), 1) if times else None,
        "min_runtime_seconds": round(min(times), 1) if times else None,
        "max_runtime_seconds": round(max(times), 1) if times else None,
        "avg_critic_score": round(statistics.mean(scores), 1) if scores else None,
        "runs": results,
    }

    # Save full detail to JSON for your own records
    with open("benchmark_results.json", "w") as f:
        json.dump(summary, f, indent=2)

    # ── Print resume-ready summary ──
    print("=" * 60)
    print("BENCHMARK SUMMARY (use these numbers on your resume)")
    print("=" * 60)
    print(f"Topics tested:        {summary['total_topics_tested']}")
    print(f"Successful runs:      {summary['successful_runs']}")
    print(f"Failed runs:          {summary['failed_runs']}")
    if summary["avg_runtime_seconds"]:
        print(f"Avg runtime:          {summary['avg_runtime_seconds']}s "
              f"(range: {summary['min_runtime_seconds']}-{summary['max_runtime_seconds']}s)")
    if summary["avg_critic_score"]:
        print(f"Avg critic score:     {summary['avg_critic_score']}/10")
    print(f"\nFull detail saved to: benchmark_results.json")
    print("=" * 60)

    return summary


if __name__ == "__main__":
    run_benchmark()