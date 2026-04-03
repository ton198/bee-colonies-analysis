import keras
import tensorflow
import numpy
import matplotlib.pyplot as plt

x_data = numpy.random.rand(100)
noise = numpy.random.normal(0, 0.1, x_data.shape)

y_data = x_data + 0.2 + noise
plt.scatter(x_data, y_data)

model = keras.Sequential()
model.add(layer=tensorflow.keras.layers.Dense(1, activation=tensorflow.keras.activations.relu, input_dim=1))
model.compile(optimizer='adam', loss='mse')
model.fit(x_data, y_data)
model.save("test.h5")

y_pre = model.predict(x_data)
plt.plot(x_data, y_pre, 'r-', lw=1)
plt.show()
