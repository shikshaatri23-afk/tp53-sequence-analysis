with open("sequence.fasta") as file:
    lines = file.readlines()

dna = ""
for line in lines[1:]:        
    dna = dna + line.strip()   

print(len(dna))
g=dna.count("G")
t=dna.count("T")
a=dna.count("A")
c=dna.count("C")
length=len(dna)
gc=((g+c)/length)*100.0
print(gc)
print("GC content:", round(gc, 2), "%")

cds = dna[143 - 1:1324]
print(len(cds))
print(cds[:3], cds[-3:])

from Bio.Seq import Seq

protein = str(Seq(cds).translate(to_stop=True))
print(len(protein))
print(protein)
