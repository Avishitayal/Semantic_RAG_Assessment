class MockGenerativeModel:
    """
    Mock implementation of Vertex AI GenerativeModel.
    Simulates AI-powered query expansion.
    """

    def __init__(self):

        self.expansion_map = {

            "How does the system handle peak load?":
                (
                    "How does the platform manage traffic spikes, "
                    "autoscaling, high concurrency, sudden workload "
                    "surges, and increased request volume?"
                ),

            "What ensures reliability during failures?":
                (
                    "How does the system provide resiliency, failover, "
                    "fault tolerance, replication, and service recovery?"
                ),

            "How are asynchronous workloads processed?":
                (
                    "How does the platform process background jobs, "
                    "distributed queues, stream processing, and "
                    "event-driven workloads?"
                )
        }

    def generate_content(self, query: str) -> str:
        """
        Expand/rewrite user query.
        """

        return self.expansion_map.get(query, query)