import numpy as np
	
def dom_eigenvector_and_eigenvalue(matr, x0, iters=1000):
	
	#Begin with the initial vector
	x_i = x0
	
	for i in range(iters):
		#Compute a new vector as matr times the current vector
		x_new = matr @ x_i
		
		#Compute the norm of the new vector 
		#(hint: np.linalg.norm)
		x_new_norm = np.linalg.norm(x_new)
		
		#Set the current vector to be the new vector normalized
		# (i.e. divide the new vector by its norm)
		x_i = x_new/x_new_norm
	
	#Dominant eigenvector is set to be the 
	#final vector in the iteration 
	dom_vector = x_i
	
	#Compute the dominant eigenvalue using 
	#the Rayleigh quotient
	dom_value = (dom_vector.T @ matr @ dom_vector)/(dom_vector.T @ dom_vector)
	
	#Round to five decimals
	#(hint: np.round)
	rounded_dom_vector = np.round(dom_vector, 5)
	rounded_dom_value  = np.round(dom_value, 5)
	
	return (rounded_dom_vector, rounded_dom_value)

print(
    dom_eigenvector_and_eigenvalue(
        np.array([
			[-0.43247440403,   0.31820400458,  -0.13920754967,   0.39968579378],
			[-4.32049396716,   2.16848295374,  -0.81502662679,   2.34007224131],
			[-2.54055643307,   1.09549810823,  -0.17378699682,   1.37601987914],
			[-1.85563649003,   0.80015788586,  -0.35005098078,   1.31052119365]
		]),
        np.array([1,1,1,1])
    )
)
