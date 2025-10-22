from unittest import expectedFailure

from ADD import add
@pytest.mark.parametrize(0,0,0), (1, 0, 1)
def add_two_nummber_return_expected_result ( first,second,expected_total):

actual_total=add(first ,second)

 assert actual_total== expected_total


