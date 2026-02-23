def assemble_context(vector_chunks, graph_data):
    graph_text = ""
    for row in graph_data:
        graph_text += f"{row['a.name']} {row['type(r)']} {row['b.name']}\n"

    return vector_chunks + "\n" + graph_text