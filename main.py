from ndarray import NDArray


#____________________________________________

arr = NDArray((3, 4, 5))

#____________________________________________

arr.assign((1, 2, 3), 100)
arr.assign((0, 0, 0), 50)
arr.assign((2, 3, 4), 200)

assert arr.read((1, 2, 3)) == 100
assert arr.read((0, 0, 0)) == 50
assert arr.read((2, 3, 4)) == 200

#____________________________________________

assert arr.read((1, 1, 1)) == 0

#____________________________________________

arr2 = NDArray((5,))
arr2.assign((3,), 25)
assert arr2.read((3,)) == 25

arr3 = NDArray((2, 3))
arr3.assign((1, 2), 75)
assert arr3.read((1, 2)) == 75

print("all tests passed successfully")