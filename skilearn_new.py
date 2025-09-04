# import pandas as pd
# import numpy as np
# from sklearn.ensemble import RandomForestClassifier
# from sklearn.model_selection import train_test_split
# from sklearn.metrics import classification_report,accuracy_score,confusion_matrix
# clf = RandomForestClassifier()


# heart_disease = pd.read_csv(r'C:\Users\John\.vscode\matplot\heart-disease.csv')
# # print(heart_disease.head())
# x = heart_disease.drop('target',axis=1)
# print(x)
# y = heart_disease['target']
# print(y)
# print(clf.get_params())
# x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.2)
# clf.fit(x_train,y_train)
# y_pred = clf.predict(x_test)
# print(y_pred)
# print(clf.score(x_train,y_train))
# print(clf.score(x_test,y_test))
# print('classification Report')
# print(classification_report(y_test,y_pred))
# print('Confusion Matix')
# print(confusion_matrix(y_test,y_pred))
# print('Accuracy Score')
# print(accuracy_score(y_test,y_pred))


import pandas as pd

data = {
    'Category': ['A', 'B', 'A', 'B', 'A'],
    'Value': [10, 20, 30, 15, 25]
}

df = pd.DataFrame(data)

grouped = df.groupby('Category')
group_sum = grouped['Value'].sum()

print(group_sum)