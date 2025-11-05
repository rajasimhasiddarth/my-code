men =[{"name":"batman","pet":"bats"},
      {"name":"superman","pet":"krypto"},
      {"name":"thomas","pet": "shelby"},
      {"name":"leo" ,"pet":"das"},
      {"name":"ragnar","pet": "raven"}]
for man in men:
    print(man["name"],man["pet"])
    import cowsay
import sys

if len(sys.argv)==2:
    cowsay.cow("hello"+sys.argv[1])