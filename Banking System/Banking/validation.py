def validate_name(name):
  if not name:
      return False
  if not name.replace(" ","").isalpha():
      return False
  if len(name.strip()) < 2:
      return False   
  return True

def validate_password(password):
    allowed_special = "@_#$%&*!"
    if len(password) < 8:
        return False
    if not any(char.isupper() for char in password):
        return False
    if not any(char.islower() for char in password):
        return False
    if not any(char.isdigit() for char in password):
        return False
    if not all(char.isalnum() or char in allowed_special for char in password):
        return False
    if not any(not char.isspace() and not char.isspace() for char in password):
        return False
    if any(char.isspace() for char in password):
        return False
    return True

