
class NDArray:

    def __init__(self, shape, fill_value=0):
        if not isinstance(shape, (tuple, list)):
            raise TypeError("Shape must be a tuple or list.")

        if len(shape) == 0:
            raise ValueError("Array must have at least one dimension.")

        for dim in shape:
            if isinstance(dim, bool) or not isinstance(dim, int):
                raise TypeError("Dimensions must be integers.")

            if dim <= 0:
                raise ValueError("Dimensions must be positive.")

        self.shape = tuple(shape)
        self.ndim = len(shape)

        self.size = 1
        for dim in self.shape:
            self.size *= dim

        self.data = [fill_value] * self.size

    def _calculate_offset(self, indices):

        if not isinstance(indices, (tuple, list)):
            raise TypeError("Indices must be a tuple or list.")

        if len(indices) != self.ndim:
            raise ValueError(
                f"Expected {self.ndim} indices, got {len(indices)}."
            )

        offset = 0

        for i in range(self.ndim):

            index = indices[i]

            if isinstance(index, bool) or not isinstance(index, int):
                raise TypeError("Indices must be integers.")

            if index < 0 or index >= self.shape[i]:
                raise IndexError(
                    f"Index {index} is out of bounds for dimension {i}."
                )

            offset = offset * self.shape[i] + index

        return offset

    def assign(self, indices, value):

        offset = self._calculate_offset(indices)

        self.data[offset] = value

    def read(self, indices):

        offset = self._calculate_offset(indices)

        return self.data[offset]
