import pytest
import assignment  # Assuming the student's file is named assignment.py

def test_docstring():
    """Check if there is a docstring at the top of the file"""
    assert assignment.__doc__ is not None

def test_quantity():
    """Check if 'quantity' exists and is an int"""
    assert hasattr(assignment, 'quantity')
    assert isinstance(assignment.quantity, int)

def test_item():
    """Check if 'item' exists and is a string"""
    assert hasattr(assignment, 'item')
    assert isinstance(assignment.item, str)

def test_size():
    """Check if 'size' exists and is a float"""
    assert hasattr(assignment, 'size')
    assert isinstance(assignment.size, float)

def test_print_statements():
    # Run the assignment script
    subprocess.run(['python3', 'assignment.py'])

    # Capture the output
    captured = capsys.readouterr()

    # Check the captured output
    assert f"{assignment.quantity} {assignment.item}s size {assignment.size}" in captured.out
    assert f"{assignment.item}s are ${price}" in captured.out