Shreyen Reddy 

To find the errors in this code , I created a test called test_one()
The test is in a separate file so I needed to import the functions from the main "getbest.py" file 

The test checks if the code correctly identifies the student with the highest mark, which should be the 
student with student number: 167381 and the mark of 90

The test does this by: opening the CSV file given called "bestdat0.csv"
:extracting the column index using built in getCols
: c=finds highest mark using findTop()
:uses assertions to confirm

The test came back with outcome #3: Error. It raised an IndexError:list index out of range error in the line
f=open(sys.argv[1]), which is an error that is not a AssertionError

After fixing the code , there is only Error #2: AssertionError on unittest. The test should intentionally break as 
 I intentionally made the student number: 12345 and they got 90 but this should be incorrect as the person who got 90 is person with student number: 167381

The second test will test the logic of the column detection and checks if the columns associated to the student and the columns asscoiated with the marks are being correctly called
 After changing the student number back to 167381, the code shows all tests have passed now 