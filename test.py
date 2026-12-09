import tensorflow as tf

print("TensorFlow:", tf.__version__)
print("GPU:", tf.config.list_physical_devices("GPU"))

with tf.device("/GPU:0"):
    a = tf.random.normal([1000, 1000])
    b = tf.random.normal([1000, 1000])
    c = tf.matmul(a, b)

print("Result device:", c.device)
print("GPU computation successful!")

# source .venv-linux/bin/activate

# cd "/mnt/c/Users/bilal/Desktop/DEEP LEARNING"
# source .venv-linux/bin/activate
# code .
