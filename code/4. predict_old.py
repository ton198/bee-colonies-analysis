
import os
import keras.models
import matplotlib.pyplot as plt
import pandas
import numpy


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


class Show:
    def __init__(self, table_path):
        self.data = pandas.read_excel(table_path, sheet_name=None)

    def show_model(self, my_model, table_name):
        source_data, diff, min_num = get_related_size(self.data[table_name][1])

        x_data = range(5, 29)
        x_data = numpy.array(x_data)
        x_data = numpy.reshape(x_data, (x_data.shape[0], 1))

        y_pre = my_model.predict(x_data)
        y_pre = anti_related_size(y_pre, diff, min_num)

        actual_data = anti_related_size(source_data, diff, min_num)

        loss = 0
        for i in range(len(y_pre)):
            loss += abs(y_pre[i]-actual_data[i])

        loss /= max(y_pre)

        plt.scatter(range(len(actual_data[5:])), actual_data[5:])

        plt.plot(range(len(y_pre)), y_pre, 'r-', lw=1)
        plt.title("Honeybee Colony Size Change Over Time in " + table_name + "\n")
        plt.savefig("./old_pic/" + table_name + ".svg", dpi=500, format="svg")
        plt.show()


def get_last_five(array):
    return array[len(array)-5:]


files = os.listdir("./old_model/")
print(files)
show = Show("handled_twice.xlsx")
for f in files:
    model = keras.models.load_model("./old_model/" + f)
    print(f)
    show.show_model(model, f.replace(".tf", ""))
