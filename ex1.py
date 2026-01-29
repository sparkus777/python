from sys import argv #import module argv dlya archivacii v script
from os.path import exists #import module dlya proverki filov

script, from_file, to_file = argv #select name of script and peredacha parametrov v script

print(f"coppy info from file {from_file} in {to_file}") 

in_file = open(from_file) #sozdanie peremenoi in_file
indata = in_file.read()

print(f"curuent file has lenght {len(indata)} byte")

print(f"is new file exist? {exists(to_file)}")
print("for cancel press CTRL+C, to continue press ENTER")
input()

out_file = open(to_file, 'w')
out_file.write(indata)

print("welldone")

out_file.close()
in_file.close()