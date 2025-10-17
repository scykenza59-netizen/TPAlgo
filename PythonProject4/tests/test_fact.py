from sec.fact import fact


def _test_fact() :
     expected_result=720
     actual_result = fact(6)

     assert actual_result == expected_result