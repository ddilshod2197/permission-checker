import os

def permission_tekshirish(fayl_nomi):
    try:
        return os.access(fayl_nomi, os.R_OK)
    except Exception as e:
        return False

fayl_nomi = input("Fayl nomini kiriting: ")
print(permission_tekshirish(fayl_nomi))
```

```python
import os

def permission_tekshirish(fayl_nomi):
    return os.path.exists(fayl_nomi) and os.access(fayl_nomi, os.R_OK)

fayl_nomi = input("Fayl nomini kiriting: ")
print(permission_tekshirish(fayl_nomi))
