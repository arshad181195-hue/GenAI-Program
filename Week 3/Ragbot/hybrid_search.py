from graph_search import graph_search
from vector_search import vector_search


def hybrid_search(question):
    # Get graph results
    graph_results = graph_search(question)

    # Get vector results
    vector_results = vector_search(question)

    context = "=== KNOWLEDGE GRAPH RESULTS ===\n\n"

    if graph_results:
        for scheme in graph_results:
            context += f"- {scheme}\n"
    else:
        context += "No graph results found.\n"

    context += "\n\n=== VECTOR SEARCH RESULTS ===\n\n"

    for i, chunk in enumerate(vector_results, start=1):
        context += f"Chunk {i}\n"
        context += chunk
        context += "\n\n"

    return context


if __name__ == "__main__":

    question = "I am a farmer looking for subsidy"

    context = hybrid_search(question)

    print(context)