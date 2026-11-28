"""Render both LangGraph graphs from code into docs/GRAPHS.md (Mermaid)."""
from agent.graphs import bid_graph, conversation_graph

b = bid_graph.build().get_graph().draw_mermaid()
c = conversation_graph.build().get_graph().draw_mermaid()
open("docs/GRAPHS.md", "w", encoding="utf-8").write(
    "# LangGraph graphs (rendered from code)\n\n## Bid graph\n\n```mermaid\n" + b + "\n```\n\n## Conversation graph\n\n```mermaid\n" + c + "\n```\n")
