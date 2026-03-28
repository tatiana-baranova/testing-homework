import pytest
from form import Form

form = Form("Admin", "qwerty")
form2 = Form('Modest', 'qwerty123', 'example@mail.ru', 'https://itproger.com')

def test_two_params():

    assert form.login == 'Admin'
    assert form.password == 'qwerty'
    assert form.email is None
    assert form.url is None

def test_four_params():
    assert form2.login == 'Modest'
    assert form2.password == 'qwerty123'
    assert form2.email =='example@mail.ru'
    assert form2.url == 'https://itproger.com'

def test_invalid_url_success():
    res =  form2.set_url('https://itproger.com')
    assert res is True
    assert form2.url == ('https://itproger.com')

def test_set_url_fail():
    form3 = Form("Test", "123")
    result = form3.set_url('https://itpror.com')
    assert result is False
    assert form3.url is None