import numpy as np
import matplotlib.pyplot as plt

def read_data(sim_data_list):

    master_data = []
    for run in sim_data_list:
        with open(run, "r") as f:
            lines = f.readlines()

            fdata = []
            for line in lines:
                s = line.strip().split(":")[1]
                fdata.append(float(s))
        master_data.append(fdata)

    return [master_data[0], master_data[1], master_data[2]]

if __name__ == "__main__":
    
    sim_data_list = ['4th_in_Pb (1).txt', '4th_in_Pb (2).txt', '4th_in_Pb (3).txt']
    #data1, data2, data3 = read_data(sim_data_list)
    #print(data1)
    #print(np.mean(data))
    data = read_data(sim_data_list)[0]
    print(np.mean(data))
    plt.hist(data, bins = 100)
    plt.xlim(0,25)
    plt.xlabel("Energy Deposited (MeV)")
    plt.ylabel("Counts")
    plt.title("Energy Deposition Spectrum (0.25'' Pb)")
    plt.yscale('log')
    plt.show()
