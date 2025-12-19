from curtempreq import getCurrentTemp
import logging

logging.basicConfig(level=logging.DEBUG)

def main():
  data=getCurrentTemp()
  """
  logging.info("data retrieved")
  for key, value in data.items():
      print(f"Key: {key} | Value: {value}")
  
  print("\n")
  logging.info("data.items")
  print(f"{data.items()}")
  
  print("\n")
  logging.info("last key with subkey")
  print(f"{data['current']['time']}")
  
  print("\n")
  logging.info("get a key")
  print(f"{data['elevation']}")
  """
  
if __name__ == "__main__":
    main()
