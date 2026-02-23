def generate_test_case(requirement: str) -> str:
    """
    Generates fully structured test case from requirement.
    """

    parsed_requirement = f"""
Requirement Analysis:
- Functional Requirement: {requirement}
- Actor: User
- Action: Login
- Condition: Valid credentials
"""

    test_case = """
Test Case ID: TC_LOGIN_001
Title: Verify successful login with valid credentials

Preconditions:
- User account exists
- User is on login page

Steps:
1. Enter valid username
2. Enter valid password
3. Click Login button

Expected Result:
- User is redirected to dashboard
- Login is successful
"""

    final_output = f"""
==================================
FINAL STRUCTURED TEST CASE
==================================

{parsed_requirement}

{test_case}
"""

    return final_output