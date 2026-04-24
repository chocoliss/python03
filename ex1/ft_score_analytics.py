import sys

if __name__ == "__main__":
    print("=== Player Score Analytics ===")

    args = sys.argv

    if len(args) < 2:
        print(
            "No scores provided. Usage: python3 ft_score_analytics.py "
            "<score1> <score2> ..."
        )
    else:
        scores = []

        for arg in args[1:]:
            try:
                value = int(arg)
            except ValueError:
                print(f"Invalid parameter: '{arg}'")
            else:
                scores.append(value)

        if scores:
            print(f"Scores processed: {scores}")
            print(f"Total players: {len(scores)}")
            print(f"Total score: {sum(scores)}")
            print(f"Average score: {sum(scores) / len(scores):.1f}")
            print(f"High score: {max(scores)}")
            print(f"Low score: {min(scores)}")
            print(f"Score range: {max(scores) - min(scores)}")
        else:
            print(
                "No scores provided. Usage: python3 ft_score_analytics.py "
                "<score1> <score2> ..."
            )
