# Model validation protocol

Every computational model should pass four checks:

1. **Units:** stocks, flows, prices, and rates have compatible units.
2. **Boundary behavior:** zero stock, carrying capacity, and terminal conditions behave as theory predicts.
3. **Comparative statics:** changing one primitive moves outcomes in the predicted direction.
4. **Numerical agreement:** the numerical solution matches an analytical benchmark when one exists.

Automated tests verify Hotelling growth, logistic maximum growth, nonnegative fish stocks, Faustmann arithmetic, and marginal-value equalization in water allocation. These checks validate implementation against the stated models; they do not establish external validity.

