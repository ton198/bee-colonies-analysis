
from abc import ABC
import keras
import numpy
import os
import pandas
from tensorflow.python.keras.layers.core import Dense


os.environ["CUDA_VISIBLE_DEVICES"] = "0"

data = pandas.read_excel("handled_twice.xlsx", sheet_name=None)
states = list(data)


def get_related_size(array: type(list)):
    min_num = array[0]
    max_num = array[0]
    for n in array:
        if min_num > n:
            min_num = n
        if max_num < n:
            max_num = n
    d = max_num - min_num
    result = numpy.zeros((len(array)))
    for iterator in range(len(array)):
        result[iterator] = (array[iterator] - min_num) / d
    return result, d, min_num


def anti_related_size(array: type(list), diff: type(int), min_number: type(int)):
    result = numpy.zeros((len(array)))
    for iterator in range(len(array)):
        result[iterator] = array[iterator] * diff + min_number
    return result


class MySequential(keras.Model, ABC):
    def __init__(self):
        super(MySequential, self).__init__()
        self.layer_array = []
        self.layer_array.append(Dense(units=100, activation="sigmoid", input_dim=1))
        for iterator in range(8):
            self.layer_array.append(Dense(units=100, activation="sigmoid"))
        self.layer_array.append(Dense(units=1, activation="linear"))

    def call(self, inputs, training=None, mask=None):
        result = inputs
        for layer in self.layer_array:
            result = layer(result)
        return result

    def __repr__(self):
        name = '{}_Model'.format(self.model_name)
        return name


for state_index in range(len(states)):
    model = keras.Sequential()
    model.add(Dense(units=100, activation="sigmoid", input_dim=1))
    for i in range(8):
        model.add(Dense(units=100, activation="tanh"))
    model.add(Dense(units=1, activation="linear"))
    model.compile(optimizer="adam", loss="mae")

    source_data = data[states[state_index]]
    source_data[1] = get_related_size(source_data[1])[0]
    x_train = source_data[1].index[:len(source_data[1].index)-5]
    x_train = numpy.reshape(x_train, (len(x_train), 1))

    y_train = source_data[1][:len(source_data[1])-5]
    y_train = numpy.array(y_train)
    y_train = numpy.reshape(y_train, (len(y_train), 1))

    x_test = source_data[1].index[len(source_data[1].index)-5:]
    x_test = numpy.reshape(x_test, (len(x_test), 1))

    y_test = source_data[1][len(source_data[1])-5:]
    y_test = numpy.array(y_test)
    y_test = numpy.reshape(y_test, (len(y_test), 1))

    print("--------------")
    print("x:")
    print(x_train)
    print("--------------")
    print("y:")
    print(y_train)
    print("--------------")

    print("----start training----")
    history = model.fit(x=x_train, y=y_train, epochs=2000, batch_size=2, validation_data=(x_test, y_test))

    print("----stop training-----")
    print(model.summary())

    model.save("./old_model/" + states[state_index] + ".tf", save_format="tf")
