import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

def seed_users():
    print("Seeding database with test users...")
    
    # 1. Create Admin user
    admin_username = 'admin_user'
    admin_password = 'adminpassword123'
    if not User.objects.filter(username=admin_username).exists():
        admin = User.objects.create_superuser(
            username=admin_username,
            email='admin@example.com',
            password=admin_password,
            role=User.Role.ADMIN
        )
        print(f"Success: Created ADMIN user: {admin_username} / {admin_password}")
    else:
        # Ensure role is ADMIN if already exists
        admin = User.objects.get(username=admin_username)
        admin.role = User.Role.ADMIN
        admin.save()
        print(f"Info: Admin user '{admin_username}' already exists. Ensured role is ADMIN.")

    # 2. Create Moderator user
    mod_username = 'mod_user'
    mod_password = 'modpassword123'
    if not User.objects.filter(username=mod_username).exists():
        mod = User.objects.create_user(
            username=mod_username,
            email='moderator@example.com',
            password=mod_password,
            role=User.Role.MODERATOR
        )
        print(f"Success: Created MODERATOR user: {mod_username} / {mod_password}")
    else:
        # Ensure role is MODERATOR if already exists
        mod = User.objects.get(username=mod_username)
        mod.role = User.Role.MODERATOR
        mod.save()
        print(f"Info: Moderator user '{mod_username}' already exists. Ensured role is MODERATOR.")

    print("Seeding finished successfully.")

if __name__ == '__main__':
    seed_users()
