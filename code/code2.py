# Code of preparation:
class MyLSTMSequential(keras.Model):
    def __init__(self):
        super(MyLSTMSequential, self).__init__()
        self.layer_array = [LSTM(units=100, return_sequences=True, activation='relu'), LSTM(units=100, activation='relu'), Dense(units=1)]
    def call(self, inputs, training=None, mask=None):
        result = inputs
        for layer in self.layer_array:
            result = layer(result)
        return result
    def __repr__(self):
        name = '{}_Model'.format(self.model_name)
        return name
model = MyLSTMSequential()
model.compile(optimizer="adam", loss="mae")
x_data = []
y_data = []
source_data = get_related_size(data[state][1])[0]
for i in range(len(source_data)-10):
    x_data.append(source_data[i:i+5])
    y_data.append((source_data[i+5],))
x_train = numpy.array(x_data)
y_train = numpy.array(y_data)
x_train = numpy.reshape(x_train, (x_train.shape[0], x_train.shape[1], 1))
x_test = []
y_test = []
for i in range(len(source_data)-10, len(source_data)-5):
    x_test.append(source_data[i:i+5])
    y_test.append((source_data[i+5],))
x_test = numpy.array(x_test)
y_test = numpy.array(y_test)
x_test = numpy.reshape(x_test, (x_test.shape[0], x_test.shape[1], 1))
model.fit(x=x_train, y=y_train, epochs=2000, batch_size=7, validation_data=(x_test, y_test))

# Codes to predict the future tendency in Problem 1:
data = pandas.read_excel("Good predict.xlsx", sheet_name="California")[1]
LSTM_model = keras.models.load_model("./good model/California.tf")
result = []
for i in data:
    result.append(i)
result, diff, min_num = get_related_size(result)
predict_source = result[24:]
predict_source = numpy.reshape(predict_source, (1, len(predict_source), 1))
print(predict_source)
for i in range(40):
    Y = LSTM_model.predict(predict_source)
    result.append(Y[0][0])
    predict_source = result[len(result)-5:]
    predict_source = numpy.reshape(predict_source, (1, len(predict_source), 1))
result = anti_related_size(result, diff, min_num)

# Codes to calculate the weights of factors in Problem 2:
def get_related_size(array):
    min_num = array[0]
    max_num = array[0]
    for n in array:
        if min_num > n:
            min_num = n
        if max_num < n:
            max_num = n
    d = max_num - min_num
    result = []
    for iterator in range(len(array)):
        result.append((array[iterator] - min_num) / d)
    return result, d, min_num
def get_inverse_related_size(array):
    min_number = array[0]
    max_num = array[0]
    for n in array:
        if min_number > n:
            min_number = n
        if max_num < n:
            max_num = n
    d = max_num - min_number
    res = []
    for iterator in range(len(array)):
        res.append((max_num-array[iterator]) / d)
    return res, d, max_num
def get_average(array):
    total = 0
    for item in array:
        total += item
    return total/len(array)
def get_temperate_difference(array1, array2):
    result = []
    for iterator in range(len(array1)):
        diff1 = abs(array1[iterator] - 22.5)
        if diff1 < 2.5:
            diff1 = 0
        diff2 = abs(array2[iterator] - 22.5)
        if diff2 < 2.5:
            diff2 = 0
        diff = diff1 + diff2
        result.append(diff)
    return result
def get_standard_difference(array):
    average = get_average(array)
    standard_difference_p = 0
    column_length = len(array)
    for item in array:
        standard_difference_p += (((item - average) ** 2) / (column_length - 1)) ** 0.5
    return standard_difference_p
def get_r(array1, array2):
    average_1 = get_average(array1)
    average_2 = get_average(array2)
    numerator = 0
    denominator_x = 0
    denominator_y = 0
    for iterator in range(len(array1)):
        xi_xa = array1[iterator] - average_1
        yi_ya = array2[iterator] - average_2
        numerator += xi_xa * yi_ya
        denominator_x += xi_xa ** 2
        denominator_y += yi_ya ** 2
    return numerator / (denominator_x ** 0.5) * (denominator_y ** 0.5)
C_list = []
for column_index in range(len(data)):
    column = data[column_index]
    standard_difference = get_standard_difference(column)
    R = 0
    for r_index in range(len(data)):
        R += 1 - get_r(column, data[r_index])
    C = standard_difference * R
    C_list.append(C)
C_total = sum(C_list)
W_list = []
for C in C_list:
    W_list.append(C/C_total)

# Codes to achieve non-dimensionalization in Problem 2:
_data = pandas.read_excel("Q2_data.xlsx")
data = []
def is_contain(array, element):
    for iterator in array:
        if iterator == element:
            return True
    return False
temperature_difference = get_temperate_difference(_data[0], _data[1])
temperature_difference = get_related_size(temperature_difference)[0]
data.append(temperature_difference)
items = [3, 5, 6]
for i in range(2, len(list(_data))):
    if is_contain(items, i):
        data.append(get_related_size(_data[i])[0])
    else:
        data.append(get_inverse_related_size(_data[i])[0])
