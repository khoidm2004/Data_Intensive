## Task 6 - Approximation for ninth root

Write a function, `ninthRoot`, that returns an approximate value for the ninth root of the input.<br>
Use the Newton's method, [https://en.wikipedia.org/wiki/Newton's_method](https://en.wikipedia.org/wiki/Newton%27s_method), with the initial guess of 1. For the ninth root this Newton's method translates to:

$$y_0 = 1$$
$$y_{n+1} = \frac{1}{9}\bigg(8y_n + \frac{x}{y_n^8}\bigg) $$

where `x` is the input value and `y_n` is the guess for the cube root after `n` iterations. For large enough `k`, $$y_k \approx \sqrt[9]{x} $$

Example steps when `x=512`:

$$y_0 = 1$$
$$y_1 = \frac{1}{9}\big(8*1 + \frac{512}{1^8}\big) \approx 57.778$$

$$y_2 \approx \frac{1}{9}\big(8*57.778 + \frac{512}{57.778^8}\big) \approx 51.358$$

$$y_3 \approx \frac{1}{9}\big(8*51.358 + \frac{512}{51.358^8}\big) \approx 46.652$$

$$...$$

You will have to decide yourself on what is the condition for stopping the iterations. (you can add parameters to the function if you think it is necessary)

Note, if your code is running for hundreds or thousands of iterations, you are either doing something wrong or trying to calculate too precise values.<br>
The example output has been calculated using less than 150 iterations in each case.
