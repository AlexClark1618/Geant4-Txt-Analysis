import numpy as np
import matplotlib.pyplot as plt
import csv

#Tasks: Read csv, only extract important values, perform calcs, use data to create graph

lead_thickness = np.array([1/16, 1/8, 1/4, 1/2, 3/4, 1, 2])
water_thickness = np.array([1/16, 1/8, 1/4, 1/2, 3/4, 1, 2, 5,10,15,20])
steel_thickness = np.array([1/16, 1/8, 1/4, 1/2, 3/4, 1, 2])

def vis_prep(analyzed_data, thickness):
    with open(analyzed_data, 'r') as file:

        reader = csv.reader(file)

        Edep_0_ratio_list = []
        Edep_1_7_ratio_list = []

        for row in reader:
            temp_list = []
            if row and row[0]!='File Name':
                temp_list = row[1::]
                Edep_0_ratio_list.append(float(temp_list[3])/float(temp_list[0]))
                Edep_1_7_ratio_list.append(float(temp_list[4])/float(temp_list[0]))

    Edep_0_mean_ratio_list = []
    Edep_1_7_mean_ratio_list = []

    Edep_0_std_ratio_list = []
    Edep_1_7_std_ratio_list = []

    j=0
    for i in range(2,len(Edep_0_ratio_list),3):
        #print(f'i:{i}')
        #print(f'j:{j}')
        Edep_0_mean_ratio_list.append(np.mean(Edep_0_ratio_list[j:i+1]))
        Edep_1_7_mean_ratio_list.append(np.mean(Edep_1_7_ratio_list[j:i+1]))
        Edep_0_std_ratio_list.append(np.std((Edep_0_ratio_list[j:i+1])))
        Edep_1_7_std_ratio_list.append(np.std((Edep_1_7_ratio_list[j:i+1])))
        j=i+1

    Runs = 3
    Edep_0_sem_ratio_list = Edep_0_std_ratio_list / np.sqrt(Runs)
    Edep_1_7_sem_ratio_list = Edep_1_7_std_ratio_list / np.sqrt(Runs)

    Edep_0_array = np.array([thickness,Edep_0_mean_ratio_list,Edep_0_std_ratio_list,Edep_0_sem_ratio_list])
    Edep_1_7_array = np.array([thickness,Edep_1_7_mean_ratio_list,Edep_1_7_std_ratio_list,Edep_1_7_sem_ratio_list])
   
    return [Edep_0_array, Edep_1_7_array]
"""
print(Edep_0_ratio_list)
print(Edep_1_7_ratio_list)
print(f'Edep_0:{Edep_0_mean_ratio_list}')
print(f'Edep_1_7:{Edep_1_7_mean_ratio_list}')
print(Edep_0_std_ratio_list)
print(Edep_1_7_std_ratio_list)
print(Edep_0_sem_ratio_list)
"""


transposed_Edep_0_data = np.transpose(vis_prep)
transposed_Edep_1_7_data = np.transpose(vis_prep)

output_file = 'water_edep_ratios.csv'

def write_csv(file):

    with open(output_file, 'w', newline = "") as file:

        writer = csv.writer(file)

        writer.writerow(['Lead Thickness', 'Mean Edep Ratio', 'Edep Std', 'Edep SEM'])
        writer.writerow(['Edep>0'])
        for row in transposed_Edep_0_data:
            writer.writerow(row)

        writer.writerow([]) 

        writer.writerow(['Edep>=1.7 MeV'])
        for row in transposed_Edep_1_7_data:
            writer.writerow(row)

    print("Written to csv file successfully")

if __name__ == "__main__":

    Pb_data = vis_prep('geant4_sim_lead_analyzed_data.csv', lead_thickness)
    water_data = vis_prep('geant4_sim_water_analyzed_data.csv', water_thickness)
    steel_data = vis_prep('geant4_sim_steel_analyzed_data.csv',steel_thickness)

    #Attenuation Formula (Tells us the percentage of particles that should be interacting based on depth)

    R = 0.005612 #m #.2209 #in #0.5612 cm Radiation length of lead
    p = 11340 #kg/m^3 density of lead
    x = np.linspace(0, 578, 1000)
    af = lambda x: 1-np.exp(-x/(R*p))

    
    plt.errorbar(288.04*lead_thickness, Pb_data[0][1], yerr=Pb_data[0][3], fmt='o-', capsize=5, label="Mean Edep > 0")
    plt.errorbar(288.04*lead_thickness, Pb_data[1][1], yerr=Pb_data[1][3], fmt='o-', capsize=5, label="Mean Edep >= 1.7 MeV")
    plt.plot(x, af(x), label="Probability of Interaction (Pb)")

    plt.xlabel("Lead Mass Thickness (kg/m^2)")
    plt.ylabel("Mean Energy Deposition Ratio")
    plt.title("Mean Ratios vs Lead Thickness")
    plt.legend()
    plt.grid()
    plt.show()
    

    plt.plot(25.4*water_thickness, water_data[0][1], marker = 'o', linestyle = '-' , label = 'Mean Edep > 0 (Water)')
    plt.errorbar(25.4*water_thickness, water_data[1][1], marker = 'o', linestyle = '-', label = 'Mean Edep >= 1.7 MeV (Water)')
    
    
    plt.errorbar(201.42*steel_thickness, steel_data[0][1], marker = 'o', linestyle = '-', label = 'Mean Edep > 0 (Steel)')
    plt.errorbar(201.42*steel_thickness, steel_data[1][1], marker = 'o', linestyle = '-', label = 'Mean Edep >= 1.7 MeV (Steel)')
    

    plt.xlabel("Material Mass Thickness (kg/m^2)")
    plt.ylabel("Mean Energy Deposition Ratio")
    plt.ylim(0,0.6)
    plt.title("Mean Ratios vs Material Thickness")
    plt.legend(loc = 'upper right')
    plt.grid()
    plt.show()
    
    
    plt.errorbar(288.04*lead_thickness, Pb_data[1][1], yerr=Pb_data[1][3], fmt='o-', capsize=5, label="Lead")
    plt.errorbar(25.4*water_thickness, water_data[1][1], marker = 'o', linestyle = '-', label = 'Water')
    plt.errorbar(201.42*steel_thickness, steel_data[1][1], marker = 'o', linestyle = '-', label = 'Steel')
    plt.xlabel("Material Mass Thickness (kg/m^2)")
    plt.ylabel("Mean Energy Deposition Ratio")
    plt.ylim(0,0.5)
    plt.title("Mean Ratios vs Material Thickness (>= 1.7 MeV Only)")
    plt.legend(loc = 'upper right')
    plt.grid()
    plt.show()
    