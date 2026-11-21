def linear_search(space, target):
    """space: list of items; returns found index, queries, and a trace."""
    trace = []
    for i, item in enumerate(space):
        hit = item in target
        trace.append({"step": i + 1, "index": i, "value": item, "match": hit})
        if hit:
            return {"found": i, "queries": i + 1, "trace": trace}
    return {"found": None, "queries": len(space), "trace": trace}