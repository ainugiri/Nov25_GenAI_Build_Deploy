# MYCIN -> expert sysin
# Diagnose : sympton, MYCIN -> recommend antibiotic treatment
# Doctors -> bacterial, 
# data
temperature = 102
cough = True
bactria_type = "gram-positive"
shape = "coccus"
# diagnosis type
if temperature > 100 and cough:
    diagnosis= "Possible flu"
elif bactria_type == "gram-positive" and shape == "coccus":
    diagnosis = "Possible streptococcus infection"
else:
    diagnosis = "unknown infection"
# treatment 
if diagnosis == "Possible flu":
    treatment = "Take rest and antiviral medicine"
elif diagnosis == "Possible streptococcus infection":
    treatment = "Penicillin"
else:
    treatment = "Further test required"
# Output
print("Diagonsis: ", diagnosis)
print("Treatment: ", treatment)