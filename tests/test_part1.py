from part1.py import *


import pytest

@pytest.mark.parametrize("deposit", [1000, 10000])
def test_calculate_intrest(deposit):
    assert calculate_intrest(deposit) == deposit * 0.03

@pytest.mark.parametrize("deposit", [10000])
def test_calculate_intrest_tier2(deposit):

    assert calculate_intrest(deposit) == 350


@pytest.mark.parametrize("deposit", [100000])
def test_calculate_intrest_tier3(deposit):
    assert calculate_intrest(deposit) == 45000


@pytest.mark.parametrize("deposit", [150000])
def test_return_interest(deposit):
    interest = calculate_interest(deposit)
    return f"{interest:.2f}"

@pytest.mark.parametrize("deposit", ["two thousand"])
def test_calculate_if_isinstance(deposit):
    with pytest.raises(ValueError, match="Deposit must not be a string."):
        calculate_intrest(deposit)

@pytest.mark.parametrize("deposit", [True])        
def test_calculate_if_isinstance_bool(deposit):
    with pytest.raises(ValueError, match="Deposit must not be a Boolean."):
        calculate_intrest(deposit)

@pytest.mark.parametrize("deposit", [-100])
def test_calculate_if_isinstance_negative(deposit):
    with pytest.raises(ValueError, match="Deposit cannot be a negative number."):
        calculate_intrest(deposit)
