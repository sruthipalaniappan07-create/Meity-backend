"""
Clean Code Example
-------------------
Demonstrates: meaningful names, small functions, guard clauses instead of
deep nesting, and comments that explain WHY rather than WHAT.
"""


# Bad: unclear names, deep nesting
def p(u):
    if u["a"]:
        if u["b"] > 18:
            return True
    return False


# Good: clear name, guard clause, single responsibility
def is_eligible_adult(user):
    # Inactive users are never eligible, regardless of age
    if not user["is_active"]:
        return False
    return user["age"] > 18


if __name__ == "__main__":
    sample_user = {"is_active": True, "age": 25}
    print("Eligible adult:", is_eligible_adult(sample_user))
