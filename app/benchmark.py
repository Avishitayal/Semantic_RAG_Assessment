import json
from pathlib import Path
from typing import List, Dict

from app.retriever import RetrievalEngine


class RetrievalBenchmark:
    """
    Benchmark Strategy A vs Strategy B retrieval.
    """

    def __init__(
        self,
        retrieval_engine: RetrievalEngine
    ):

        self.retrieval_engine = retrieval_engine

        self.benchmark_queries = [

            "How does the system handle peak load?",

            "What ensures reliability during failures?",

            "How are asynchronous workloads processed?"
        ]

    def run_benchmark(self) -> List[Dict]:
        """
        Execute benchmark comparisons.
        """

        benchmark_results = []

        for query in self.benchmark_queries:

            # -----------------------------------------
            # Strategy A
            # -----------------------------------------
            raw_results = (
                self.retrieval_engine.raw_vector_search(
                    query=query,
                    top_k=3
                )
            )

            # -----------------------------------------
            # Strategy B
            # -----------------------------------------
            expanded_response = (
                self.retrieval_engine.expanded_vector_search(
                    query=query,
                    top_k=3
                )
            )

            benchmark_results.append({

                "query": query,

                "strategy_a": raw_results,

                "expanded_query":
                    expanded_response["expanded_query"],

                "strategy_b":
                    expanded_response["results"]
            })

        return benchmark_results

    def save_json_report(
        self,
        benchmark_results: List[Dict],
        output_path: str
    ) -> None:
        """
        Save benchmark output as JSON.
        """

        output_file = Path(output_path)

        output_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(output_file, "w", encoding="utf-8") as file:

            json.dump(
                benchmark_results,
                file,
                indent=4
            )

    def save_markdown_report(
        self,
        benchmark_results: List[Dict],
        output_path: str
    ) -> None:
        """
        Save benchmark comparison as markdown.
        """

        output_file = Path(output_path)

        output_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        markdown_lines = []

        markdown_lines.append(
            "# Retrieval Benchmark Report\n"
        )

        markdown_lines.append(
            "## Strategy Comparison\n"
        )

        for result in benchmark_results:

            markdown_lines.append(
                f"## Query\n"
            )

            markdown_lines.append(
                f"**Input Query:** "
                f"{result['query']}\n"
            )

            markdown_lines.append(
                f"### Expanded Query\n"
            )

            markdown_lines.append(
                f"{result['expanded_query']}\n"
            )

            # -------------------------------------
            # Strategy A
            # -------------------------------------
            markdown_lines.append(
                "### Strategy A — Raw Vector Search\n"
            )

            for idx, item in enumerate(
                result["strategy_a"],
                start=1
            ):

                markdown_lines.append(
                    f"{idx}. "
                    f"(Score: {item['score']:.4f})\n"
                )

                markdown_lines.append(
                    f"{item['document']}\n"
                )

            # -------------------------------------
            # Strategy B
            # -------------------------------------
            markdown_lines.append(
                "### Strategy B — AI-Enhanced Retrieval\n"
            )

            for idx, item in enumerate(
                result["strategy_b"],
                start=1
            ):

                markdown_lines.append(
                    f"{idx}. "
                    f"(Score: {item['score']:.4f})\n"
                )

                markdown_lines.append(
                    f"{item['document']}\n"
                )

            markdown_lines.append(
                "---\n"
            )

        with open(output_file, "w", encoding="utf-8") as file:

            file.write("\n".join(markdown_lines))