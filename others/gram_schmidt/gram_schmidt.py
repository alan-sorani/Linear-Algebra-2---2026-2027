from sympy import symbols, integrate, sympify, sqrt, expand, collect

x = symbols('x')
a,b,c = symbols(['a','b','c'])

def inner_product_1(f,g):
    return integrate(f*g, (x, 0, 1))

def inner_product_2(f, g):
    product = sympify(f * g)
    return sum(product.subs(x, i) for i in (-1, 0, 1))

def gram_schmidt(base, inner_product):
    res = []
    for i in range(len(base)):
        w = base[i]
        for j in range(i):
            w = w - inner_product(w, res[j]) * res[j]
        v = w / sqrt(inner_product(w,w))
        res.append(v)
    return res

def project_on_span(v, base, inner_product):
    orthonormal_base = gram_schmidt(base, inner_product)
    projection = sum((inner_product(v, u) * u for u in orthonormal_base), 0)
    return collect(expand(projection), x)
