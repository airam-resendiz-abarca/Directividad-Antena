import numpy as np

C = 0.5772

iter = 50

angles = [0,45,90,180]
distances = [1/8,1/4,3/8,1/2,5/8,3/4,7/8,0.95,1,1.05]


def F_Theta(teta,dis):
    return pow(
        (np.cos( np.pi*dis*np.cos(teta))-np.cos(np.pi*dis ))/( np.sin(teta) ),
        2
    )

def fact(n):
    o = 1
    for i in range(1,n+1):
        o *= i
    return o


def Ci(x):
    temp = sum(pow(-1,k) * ( pow(x,2*k) )/( 2*k*np.math.factorial(2*k) ) for k in range(1,iter))
    return (
        C + np.log(x) + temp

    )

def Si(x):
    return sum(
        pow(-1, k)
        * (pow(x, (2 * k) + 1))
        / (((2 * k) + 1) * np.math.factorial((2 * k) + 1))
        for k in range(iter)
    )


def Q_F(x):
    b = 2*np.pi*x
    return(
        C + np.log(b)-Ci(b)+(np.sin(b)/2)*(Si(2*b) - 2*Si(b)) + (np.cos(b)/2)*(C+np.log(b/2)+ Ci(2*b)-2*Ci(b))
    )


def Direct(theta,lamb):
    return (2* F_Theta(theta,lamb)/Q_F(lamb))


if __name__ == "__main__":

    for i in distances:
        print("\n%0.2f lambda" %(i),end = "\n")
        for j in angles:
    
            print("Directivity at %d\t%.2f" %(j,Direct(j,i)))