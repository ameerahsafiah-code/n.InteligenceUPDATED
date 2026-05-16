import pandas as pd
import numpy as np

def generate_visual_data():
    months = ['Jan', 'Feb', 'Mac', 'Apr', 'Mei', 'Jun', 'Jul', 'Ogos', 'Sept', 'Okt']
    data = pd.DataFrame({
        'Bulan': months,
        'Minat Pasaran': np.random.randint(40, 100, size=10),
        'Keyakinan Pelabur': np.random.randint(50, 95, size=10)
    })
    return data