def test():
    for i in range(3):
        yield i
        
if __name__ == "__main__":
    gen =  test()
    for i in gen:
        print(i)
  