"""
Tests for ../app.py

Run from the project directory (not the tests directory) with the invocation `pytest tests/tests.py`
"""
import streamlit as st
from streamlit.testing.v1 import AppTest

from streamlit.testing.v1 import AppTest

def test_button_decrements_counter():
    at = AppTest.from_file("app.py").run()

    at.session_state.count = 5 
    at.button(key="decrement").click().run()

    assert at.session_state.count == 4

def test_button_decrements_counter_no_below_zero():
    at = AppTest.from_file("app.py").run()

    at.session_state.count = 0 
    at.button(key="decrement").click().run()

    assert at.session_state.count == 0

def test_button_increments_counter_ten_x():
    at = AppTest.from_file("app.py").run()

    at.session_state.count = 10 
    at.session_state.ten_x = True 
    at.button(key="increment").click().run()

    assert at.session_state.count == 20

def test_button_decrements_counter_ten_x():
    at = AppTest.from_file("app.py").run()

    at.session_state.count = 15 
    at.session_state.ten_x = True 
    at.button(key="decrement").click().run()

    assert at.session_state.count == 5



def test_button_increments_counter_one_hundred_x():
    at = AppTest.from_file("app.py").run()

    at.session_state.count = 0
    at.session_state.hundred_x = True 
    at.button(key="increment").click().run()

    assert at.session_state.count == 100

    # Initialize session state
    at.session_state.count = 0
    at.session_state.ten_x = False

    # Increment once at 1x, once at 10x.
    at.button(key="increment").click().run()
    at.checkbox(key="ten_x").check().run()
    at.button(key="increment").click().run()

    # Check text value
    assert at.markdown[0].value == "Total count is 11"