import pytest
from GothamCityCommerce import CancelInput, CancelInputInt, NameCheck, CheckString
from unittest.mock import patch

def test_CancelInput(monkeypatch):
    monkeypatch.setattr('builtins.input',lambda _:"cancel")
    assert CancelInput(message="Test1")=="cancel"

    monkeypatch.setattr('builtins.input',lambda _:"Shawaza")
    assert CancelInput("Test2")=="Shawaza"

    monkeypatch.setattr('builtins.input',lambda _:"Brandon")
    assert CancelInput("Test3")=="Brandon"

def test_CancelInputInt(monkeypatch):
    monkeypatch.setattr('builtins.input',lambda _:"Invalid")
    assert CancelInputInt("Test1")==None

    monkeypatch.setattr('builtins.input',lambda _:"-1")
    assert CancelInputInt("Test2")==None

    monkeypatch.setattr('builtins.input',lambda _:"50")
    assert CancelInputInt("Test3")==50

def test_NameCheck():
    assert NameCheck("Brandon")==True
    assert NameCheck("Laura")==True
    assert NameCheck("Brandon123")==True
    assert NameCheck("b")==False
    assert NameCheck("bbbbbbbbshawazaBradpitt12345")==False
    assert NameCheck("Brandon!78")==True

def test_Checkstring():
    assert CheckString("Brandon")==True
    assert CheckString("Brandon Lancelot")==True
    assert CheckString("Brandon123")==False
    assert CheckString("")==False
