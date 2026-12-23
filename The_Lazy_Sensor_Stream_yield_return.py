# The Educational Challenge
# Python iterators and generators can produce data one item at a time, without storing the entire sequence in memory. This is called lazy evaluation.

# Calling list(...) on a stream consumes it completely. For a very large or infinite stream, this can exhaust memory or never finish.

# A generator function uses yield to return an item and pause until the caller requests another one. Other correct lazy implementations are also accepted.

# Your Task
# You are processing an incoming stream of data from an IoT temperature sensor.

# Implement get_valid_readings(sensor_stream). The input is an iterable of integers, which may be finite or infinite. It may also be a single-pass iterator.

# Return a lazy iterable containing only readings greater than 0. Zero and negative numbers are sensor errors. Preserve the original order and any duplicate positive readings.

# The Catch: Creating the result must not consume any readings. As results are requested, consume only enough input to find each next valid reading. Do not materialize the entire stream or read ahead beyond the next requested result.

# Examples
# list(get_valid_readings([10, -1, 0, 25, -5, 30]))
# # [10, 25, 30]

# from itertools import cycle, islice

# sensor_stream = cycle([15, -1, 20, 0, 22])  # Infinite input
# list(islice(get_valid_readings(sensor_stream), 5))
# # [15, 20, 22, 15, 20]

def get_valid_readings(sensor_stream):
    """Lazily yield readings greater than zero, preserving their order."""
    for reading in sensor_stream:
        if reading > 0:
            yield reading