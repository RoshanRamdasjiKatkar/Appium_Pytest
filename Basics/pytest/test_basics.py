import pytest

@pytest.fixture(scope='module')
def setup():
    print("Setup browser")
    yield
    print("CLose browser")

def test_one(setup):
    print("Ths is test 01\n")

def test_two(setup):
    print("Ths is test 02\n")

def test_three(setup):
    print("Ths is test 03\n")

def test_four(setup):
    print("Ths is test 04\n")

