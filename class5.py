user_role="admin"
security_clearance=7
watch_list=False
if user_role=="admin" and security_clearance>4 and not watch_list:
    print("access granted")
else:
    print("access denied")
