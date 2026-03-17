import numpy as np
from sklearn.linear_model import LinearRegression

class LatencyDetector:
    def __init__(self, window_size=5, threshold=0.5):
        self.model = LinearRegression()
        self.window_size = window_size
        self.threshold = threshold
        self.data = []
        self.is_trained = False

    def detect(self, latency):
        # store latency
        self.data.append(latency)

        # wait until enough normal data
        if len(self.data) < self.window_size:
            return False, f"Collecting data... ({len(self.data)}/{self.window_size})"

        # train ONLY ON INITIAL NORMAL DATA
        if not self.is_trained:
            X_train = np.arange(self.window_size).reshape(-1, 1)
            y_train = np.array(self.data[:self.window_size])

            self.model.fit(X_train, y_train)
            self.is_trained = True

        # predict expected latency
        predicted = self.model.predict([[len(self.data)]])[0]

        # anomaly detection
        if latency > 2:
            
            return True, f"⚠️ Attack Detected! (Latency: {latency:.2f}s)"

        return False, f"Normal (Latency: {latency:.2f}s)"

    


