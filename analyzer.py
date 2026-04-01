def analyze_query(query):
    suggestions = []

    if "SELECT *" in query.upper():
        suggestions.append("Avoid SELECT *. Specify only required columns.")

    if "WHERE" not in query.upper():
        suggestions.append("Query missing WHERE clause. May scan full table.")

    if "JOIN" in query.upper() and "ON" not in query.upper():
        suggestions.append("JOIN without ON condition detected.")

    if "LIKE '%" in query.upper():
        suggestions.append("Leading wildcard LIKE slows index usage.")

    if "ORDER BY" in query.upper():
        suggestions.append("Ensure ORDER BY columns are indexed.")

    return suggestions