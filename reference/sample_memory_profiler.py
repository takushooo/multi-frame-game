import numpy as np
import pandas as pd
from memory_profiler import profile

@profile
def main():
    ## サンプルでデータを作っているので、ここの処理はなんでも良い
    print("Create Sample Data")
    df = pd.DataFrame(np.zeros((10000, 10000)))

    print("Show Sample Data")
    print(df)


if __name__ == '__main__':
    main()