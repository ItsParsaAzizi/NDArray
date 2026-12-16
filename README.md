# NDArray

## Introduction

NDArray is a Python project that implements an N-dimensional array. It allows users to create arrays with different numbers of dimensions and access their elements using two main methods.

The `assign()` method is used to store a value at a specific position, while the `read()` method is used to retrieve a value from that position.

## Features

- Supports arrays with any number of dimensions.
- Stores all elements in a one-dimensional Python list.
- Calculates memory offsets manually.
- Uses Row-Major memory layout.
- Validates dimensions and indices.
- Handles invalid inputs using Python exceptions.

## Memory Layout

The project uses Row-Major Order to store array elements. This means that the last dimension changes fastest.

For example, an array with the shape (3, 4, 5) contains 60 elements. To access an element, its multidimensional indices must be converted into a single offset in the one-dimensional storage list.

The offset is calculated using the following formula:

Offset = i0 * (d1 * d2 * ... * dn) + i1 * (d2 * ... * dn) + ... + in

For example, in an array with shape (3, 4, 5), the element at position (1, 2, 3) has the following offset:

Offset = 1 * 4 * 5 + 2 * 5 + 3 = 33

Therefore, the element is stored at index 33 in the underlying list.

## Error Handling

The implementation checks all dimensions and indices before accessing the array.

It uses TypeError for invalid data types, ValueError for invalid dimensions or an incorrect number of indices, and IndexError when an index is outside the valid range.

## Time and Space Complexity

Let N represent the number of dimensions and S represent the total number of elements.

- Initialization: O(S)
- Offset Calculation: O(N)
- assign(): O(N)
- read(): O(N)
- Space Complexity: O(S + N)

## Project Structure

The project contains three files:

- ndarray.py: Contains the NDArray class and its main methods.
- main.py: Contains basic tests for the implementation.
- README.md: Provides project documentation.

## Running the Project

To run the project and execute the tests, use the following command:

python main.py

If all tests pass, the program displays: All tests passed successfully!
