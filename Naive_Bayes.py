from sklearn.naive_bayes import GaussianNB

x = [[1],[2],[3],[6],[7]]

y = [0,0,0,1,1]

model = GaussianNB()

model.fit(x,y)

print(model.predict([[4]]))