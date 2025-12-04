import statistics as stats

class MyStatistics:
    def __init__(self, numbers=None):
        if not numbers:  # Prevent empty list errors
            raise ValueError("The list of numbers cannot be empty.")
        self._numbers = [float(x) for x in numbers]
        self._mean = None
        self._median = None
        self._mode = None
        self._variance = None
        self._standard_deviation = None
        self._variance = None
        self._calculate_all()

    def _calculate_all(self):
        self._calculate_median()
        self._calculate_mode()
        self._calculate_mean()
        self._calculate_variance()
        self._calculate_standard_deviation()

    def _calculate_mean(self):
        self._mean = stats.mean(self._numbers)

    def _calculate_median(self):
        self._median = stats.median(self._numbers)

    def _calculate_mode(self):
        try:
            self._mode = stats.mode(self._numbers)
        except stats.StatisticsError:
            self._mode = "No unique mode"

    def _calculate_standard_deviation(self):
        self._standard_deviation = stats.stdev(self._numbers)

    def _calculate_variance(self):
        self._variance = stats.variance(self._numbers)

    #Getter methods
    def get_numbers(self):
        return self._numbers
    def get_mean(self):
        return self._mean
    def get_median(self):
        return self._median
    def get_mode(self):
        return self._mode
    def get_variance(self):
        return self._variance
    def get_standard_deviation(self):
        return self._standard_deviation

    #Setter method
    def set_numbers(self, numbers):
        self._numbers = numbers
        self._calculate_all()