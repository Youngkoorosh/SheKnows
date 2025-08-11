a = {"koorosh":1,"mehrshad":2, "BigKoorosh":3}
a["ali"] = a.get("ali", 5) + 1 # this important line man reminde it...
print(a.get("koorosh", "nabode haji"))
print(a)
