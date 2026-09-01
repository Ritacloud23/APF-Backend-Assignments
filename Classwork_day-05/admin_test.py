from user import Admin

admin = Admin(
    "Antho",
    "Eric",
    30,
    "Male",
    180,
    "O+",
    ["can add post", "can delete post", "can ban user"],
)

admin.privileges.show_privileges()