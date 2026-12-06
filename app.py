def disk_usage_percent(used, total):
    if total <= 0:
        raise ValueError("Total must be greater than zero")

    if used < 0 or used > total:
        raise ValueError("Invalid used disk value")

    return round((used / total) * 100, 2)


if __name__ == "__main__":
    print(disk_usage_percent(75, 100))
