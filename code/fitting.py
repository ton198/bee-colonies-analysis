import numpy
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import Pipeline
import pandas
from sklearn.metrics import mean_squared_error
import matplotlib.pyplot as plt


data = pandas.read_excel("handled_twice.xlsx", sheet_name="California")
X = data[1].index
Y = data[1]
X = numpy.array(X)
Y = numpy.array(Y)
X = X.reshape(-1, 1)
Y = Y.reshape(-1, 1)


def polynomial_model(degree):
    polynomial_features = PolynomialFeatures(degree=degree, include_bias=False)  # 生成degree阶多项式
    linear_regression = LinearRegression(normalize=True)  # 线性回归实例化，并且正规化
    pipeline = Pipeline([("polynomial_features", polynomial_features), ("linear_regression", linear_regression)])  # 流水线
    return pipeline


degrees = [30]  # 多项式的阶数
results = []  # 结果数组
for d in degrees:  # 运行四次
    model = polynomial_model(degree=d)  # 生产degree多项式模型
    model.fit(X, Y)  # 将X,Y扔到模型里面去训练
    results.append({"model": model})  # 追加对应数据到results里面

# subplotpars只是控制各下属图形高度上的间距为0.3
for i, r in enumerate(results):  # 循环四次
    plt.scatter(X, Y, s=5, c='b', alpha=0.5)  # 蓝色的散点
    plt.plot(X, r["model"].predict(X), 'r-')  # 预测的曲线

plt.show()

print(results)
