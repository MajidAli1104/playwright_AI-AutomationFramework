from utilities.test_data_reader import read_json

def test_read_Valid_login_data():
    data = read_json("login_data.json")
    username = data["Valid_User"]["Username"]
    password=data["Valid_User"]["password"]
    assert username == "abc"
def test_read_InValid_login_data():
    data = read_json("login_data.json"  )  
    InvalidUser = data["Invalid_user"]["Username"]
    Invalidpassword=data["Invalid_user"]["password"]
    assert InvalidUser == "Wrong"
    
def test_read_Empty_login_data():
    data = read_json("login_data.json"   )    
    EmptyUser = data["empty_user"]["Username"]
    Emptypassword=data["empty_user"]["password"]
    assert EmptyUser == ""


