import numpy as np
import matplotlib.pyplot as plt
import csv
from Root_Txt_hist import read_data

def analyze_data(sim_data_list):

    sim_data = read_data(sim_data_list)
    
    length_list = [len(sim_data[i]) for i in range(len(sim_data))]
    mean_list = [np.mean(sim_data[i]) for i in range(len(sim_data))]
    std_list = [np.std(sim_data[i]) for i in range(len(sim_data))]
    
    Edep_0_list = []
    Edep_1_7_list = []
    for i in sim_data:
        Edep_0 = 0
        Edep_1_7 = 0
        for d in i:
            if d>0:
                Edep_0 += 1
            if d>=1.7:
                Edep_1_7 += 1
        Edep_0_list.append(Edep_0)
        Edep_1_7_list.append(Edep_1_7)

    analyzed_data_list = [sim_data_list,length_list, mean_list, std_list, Edep_0_list, Edep_1_7_list]
    return np.array(analyzed_data_list)

output_file = "geant4_sim_Pb25_analyzed_data.csv"

def write_csv(sim_data_list):

    transposed_analyzed_data = np.transpose(analyze_data(sim_data_list))

    with open(output_file, 'a', newline = "") as file:

        writer = csv.writer(file)

        writer.writerow(['File Name', 'Events', 'Edep Mean', 'Edep Std', '#Edep>0', '#Edep>=1.7'])
        for row in transposed_analyzed_data:
            writer.writerow(row)

        writer.writerow([]) 

    print("Written to csv file successfully")

if __name__ == "__main__":
    '''
    Pb_data_list = [['Pb_16th.txt','Pb_16th.txt','Pb_16th.txt'],
                    ['Pb_8th.txt','Pb_8th.txt','Pb_8th.txt'],
                    ['Pb_4th.txt','Pb_4th.txt','Pb_4th.txt'],
                    ['Pb_Half.txt','Pb_Half.txt','Pb_Half.txt'],
                    ['Pb_75.txt','Pb_75.txt','Pb_75.txt'],
                    ['Pb_1.txt','Pb_1.txt','Pb_1.txt'],
                    ['Pb_2.txt','Pb_2.txt','Pb_2.txt'],
    ]
    
    
    water_data_list = [['Water_16th.txt','Water_16th.txt','Water_16th.txt'],
                    ['Water_8th.txt','Water_8th.txt','Water_8th.txt'],
                    ['Water_4th.txt','Water_4th.txt','Water_4th.txt'],
                    ['Water_Half.txt','Water_Half.txt','Water_Half.txt'],
                    ['Water_75.txt','Water_75.txt','Water_75.txt'],
                    ['Water_1.txt','Water_1.txt','Water_1.txt'],
                    ['Water_2.txt','Water_2.txt','Water_2.txt'],
                    ['Water_5.txt','Water_5.txt','Water_5.txt'],
                    ['Water_10.txt','Water_10.txt','Water_10.txt'],
                    ['Water_15.txt','Water_15.txt','Water_15.txt'],
                    ['Water_20.txt','Water_20.txt','Water_20.txt']                       
    ]

    
    steel_data_list = [
                       ['Steel_16th.txt','Steel_16th.txt','Steel_16th.txt'],
                       ['Steel_8th.txt','Steel_8th.txt', 'Steel_8th.txt'],
                       ['Steel_4th.txt','Steel_4th.txt','Steel_4th.txt'],
                       ['Steel_Half.txt','Steel_Half.txt','Steel_Half.txt'],
                       ['steel_75.txt','steel_75.txt','steel_75.txt'],
                       ['Steel_1.txt','Steel_1.txt','Steel_1.txt'],
                       ['Steel_2.txt','Steel_2.txt','Steel_2.txt'],
                       
                       
    ]
    '''
    
    Pb25_data_list = [
      ['25Pb_05S.txt','25Pb_05S.txt','25Pb_05S.txt'],
      ['25Pb_07S.txt','25Pb_07S.txt','25Pb_07S.txt'],
      ['25Pb_08S.txt','25Pb_08S.txt','25Pb_08S.txt'],
      ['25Pb_09S.txt','25Pb_09S.txt','25Pb_09S.txt'],
      ['25Pb_1S.txt','25Pb_1S.txt','25Pb_1S.txt'],
      ['25Pb_1_5S.txt','25Pb_1_5S.txt','25Pb_1_5S.txt'],
      ['25Pb_2S.txt','25Pb_2S.txt','25Pb_2S.txt'],
      ['25Pb_3S.txt','25Pb_3S.txt','25Pb_3S.txt'],
      ['25Pb_4S.txt','25Pb_4S.txt','25Pb_4S.txt'],
      ['25Pb_5S.txt','25Pb_5S.txt','25Pb_5S.txt'],
      ['25Pb_75S.txt','25Pb_75S.txt','25Pb_75S.txt'],
      ['25Pb_10S.txt','25Pb_10S.txt','25Pb_10S.txt'],
      ['25Pb_RLS.txt','25Pb_RLS.txt','25Pb_RLS.txt']

    ]

    with open(output_file, 'w', newline = "") as file:
        pass

    for l in Pb25_data_list:
        write_csv(l)

    
