from flask import Blueprint, render_template, request
bp = Blueprint('poly', __name__, url_prefix='/poly')


def model_poly():
    import pandas as pd
    dataset = pd.read_csv('data/PolynomialRegressionData.csv')
    X = dataset.iloc[:, :-1].values
    y = dataset.iloc[:, -1].values

    from sklearn.preprocessing import PolynomialFeatures
    poly = PolynomialFeatures(degree=2)
    X_poly = poly.fit_transform(X)

    from sklearn.linear_model import LinearRegression
    poly_reg = LinearRegression()
    poly_reg.fit(X_poly, y)
    return poly_reg

@bp.route('/predict')
def predict():
    model = model_poly()
    hour = int(request.args['hour'])
    
    from sklearn.preprocessing import PolynomialFeatures
    poly = PolynomialFeatures(degree=2)
    hour_poly = poly.fit_transform([[hour]])
    pred = model.predict(hour_poly)
    return f'{pred[0]:.2f}'

@bp.route('/')
def poly():
    return render_template('index.html', pageName='poly.html', title='다항회귀')