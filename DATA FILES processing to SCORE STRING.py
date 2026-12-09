# -*- coding: utf-8 -*-
"""
Created on Sun Nov 21 21:40:49 2021

@author: Shaun
"""

import pandas as pd
import random

file = open("C:/Users/Shaun/OneDrive/Desktop/TextFileManipulations.txt", "r")  #please input file path with type over here.
global data                                                               # global variable main_data

global maximumField1
global minimumField1
global maximumField2
global minimumField2

data = file.readlines()

def findMaximumField1():
    temp = 0.0
    for i in range(len(data)):
        reference = float(data[i][0])
        if (reference >= temp):
            temp = reference
    return temp

def findMinimumField1():
    temp = 0.0
    for i in range(len(data)):
        reference = float(data[i][0])
        if (reference <= temp):
            temp = reference
    return temp

def findMaximumField2():
    temp = 0.0
    for i in range(len(data)):
        data[i] = data[i].strip('\n').split('\t')
        data[i][1] = data[i][1].strip(' ')
        reference = float(data[i][1])
        if (reference >= temp):
            temp = reference
    return temp

def findMinimumField2():
    temp = 0.0
    for i in range(len(data)):
        reference = float(data[i][1])
        if (reference <= temp):
            temp = reference
    return temp

maximumField1 = findMaximumField1()
minimumField1 = findMinimumField1()
maximumField2 = findMaximumField2()
minimumField2 = findMinimumField2()

def fileNumbersScaled():
    final = 0.0
    for i in range(len(data)):
        reference = float(data[i][0])
        reference = (reference-minimumField1)/(maximumField1-minimumField1)
        reference = reference/100
        final = "{:.2f}.".format(reference)
        data[i][0] = str(final)
    
    final = 0.0
            
    for j in range(len(data)):
        reference = float(data[i][1])
        reference = (-1)*((reference-maximumField2)/(maximumField2-minimumField2))
        final = "{:.2f}.".format(reference)
        data[i][1] = str(final)


main_file = open("C:/Users/Shaun/OneDrive/Desktop/TextFileManipulations.txt", "r")  #please input file path with type over here.
global main_data                                                               # global variable main_data

main_data = main_file.readlines()
                                                                               # data list from txt file
data_list = list()                                                             # data list to be used to store output of all functions                                                                # score list to be used to represent all functions data output, to be used by csound              

data_list.clear()
                                                          
def makeScoreInstrumentField_1():                                              # using i8 as output, appending to a final list
     myList = list()
     for i in range(len(main_data)):
         myList.append("i8")
     data_list.append(myList)           
       
def makeScoreStartField_2():                                                        
    myList = list()                                                            # this function auto generates the start time of the sound instances using random.uniform, range from 0 to 9. This is then sorted so that there is no interpretation error in CSOUND
    for i in range(len(main_data)):
        x = round(random.uniform(0,9),2)
        myList.append(str(x))
    data_list.append(myList)
    
def makeScoreDurField_3():                                                     # this functions auto generates the duration time for sound instances using random. 
    myList = list()
    for i in range(len(main_data)):
        x = 5
        myList.append(str(x))
    data_list.append(myList)
        
                                                                               # appending the data from the txt file using a loop into a list, then append that list onto global variable, data_list                                                                                 
def makeScoreAmpField_4():
    myList = list()
    for i in range(len(main_data)):
        main_data[i] = main_data[i].strip('\n').split('\t')
        main_data[i][-1] = main_data[i][-1].strip(' ')
        myList.append(data[i][0])
    data_list.append(myList)
     
def makeScoreRvbtTimeField_5():                                                # reverb time,appending data from a our txt file as a list onto the global variable, data_list
    myList = list()
    for i in range(len(main_data)):
        myList.append(data[i][1])
    data_list.append(myList)
    
        
def makeScoreRvbGainField_6():                                                 # same with reverb gain, its randomly generated, from 0 to 1     
    myList = list()
    for i in range(len(main_data)):
        x = round(random.uniform(0,1),2)
        myList.append(str(x))
    data_list.append(myList)
    
            
def cyclingScore():                                                            # transposing the nested list to a pandas dataframe. 
    score_data_frame = pd.DataFrame (data_list).transpose()
    return score_data_frame

makeScoreInstrumentField_1()                                                                
makeScoreStartField_2()
makeScoreDurField_3()
makeScoreAmpField_4()
makeScoreRvbtTimeField_5()
makeScoreRvbGainField_6()                                                      # We are calling all of the methods over here     
score_data_frame = cyclingScore()                                              # Assigning a data frame variable to the return of the cyclingScore() method 
score_data_frame = score_data_frame.sort_values(by = [1])                      # We are sorting the start times over here, so that interpretation errors are avoided in CSOUND         
score_data_frame = score_data_frame.set_index(0)                               # This line gets rid of the any indices as a column 
score_string = score_data_frame.to_string()                                    # This line converts the edited data frame into a string, now it can be used by CSOUND.

for i in range(11):
    score_string = score_string[i:]
    

    
import ctcsound




instrument8 = '''
                   instr 8
iscale = 0.005
idur      =         p3
iamp      =         p4 
iamp = iamp * iscale
irvbtime  =         p5
irvbgain  =         p6

asig      soundin   "Asteroid Wave File_Mono.wav"
arampsig  =         asig
aeffect   reverb    asig, irvbtime
arvbretrn =         aeffect * irvbgain

          out       arampsig + arvbretrn

          endin
          

'''
foxScoreI8 = score_string



cs = ctcsound.Csound()       # create an instance of Csound
cs.setOption("-d")
cs.setOption("-odac")        # Set dac as output option for Csound
cs.compileOrc(instrument8)     # Compile the Orchestra from the accidentOrchestra
cs.readScore(foxScoreI8)      # Read in Score from pre-written String
cs.start()   # When compiling to score from strings, this call is necessary before performing

while (cs.performKsmps() == 0):  # The main performance loop perform one block of sound at a time
 # pass         # or continue    # and keep processing while the 'performer' returns 0 
    continue
cs.reset()
    
