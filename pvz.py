import requests

def getInfo():
   url = "https://pvz-2-api.vercel.app/api/zombies/wizard%20zombie"
   try:
       response = requests.get("https://pvz-2-api.vercel.app/api/zombies/wizard%20zombie")
       if response.status_code == 200:
           info = response.json()
           print("Zombie name: ", info["name"])
           print("Zombie toughness: ", info["toughness"])
           print("Zombie speed: ", info["speed"])
           print("Zombie description: ", info["description"])

       else:
           print(response.status_code)
           return "Error: Could not retrieve information."
           
   except Exception as e:
       return f"Error: {str(e)}"
print(getInfo())