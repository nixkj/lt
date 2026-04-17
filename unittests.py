from getbest import getCols,findTop
# imported files from getbest function


def test_one():
    f=open("bestdat0.csv","r")
    num_col,mark_col=getCols(f)
    best_idx,best= findTop(f,num_col,mark_col)

    assert best_idx=="167381"
    assert best ==9000

def test_two(): 
    f=open("bestdat0.csv","r")
    num_col,mark_col=getCols(f)

    assert num_col==1 # Student Number is 2nd column
    assert mark_col==2 #mark is 3rd column 

if __name__=="__main___":
    test_one()
    test_two()
    print("test passed ")
    # Display test on terminal/console 