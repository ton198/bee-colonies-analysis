import pandas
import keras
import numpy
import matplotlib.pyplot as plt


def get_related_size(array: type(list)):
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
        res.append((array[iterator] - min_number) / d)
    return res, d, min_number


def anti_related_size(array: type(list), different: type(int), min_number: type(int)):
    res = []
    for iterator in range(len(array)):
        res.append(array[iterator] * different + min_number)
    return res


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
#result_percent = []

#for i in range(27, len(result)):
#    result_percent.append((result[i] - result[27])/result[27])

#frame = pandas.DataFrame(numpy.zeros((len(result_percent), 2)))
#frame[1] = result_percent

# with pandas.ExcelWriter("Q3_data.xlsx") as writer:
#     frame.to_excel(writer)

plt.scatter(range(len(result)), result)
plt.plot(range(len(result)), result)
plt.show()
