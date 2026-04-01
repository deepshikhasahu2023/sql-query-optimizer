from analyzer import analyze_query

if __name__ == "__main__":
    query = input("Enter SQL Query: ")
    result = analyze_query(query)
    print("\nOptimization Suggestions:")
    for r in result:
        print("- " + r)