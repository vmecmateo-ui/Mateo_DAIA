"""
Módulo de cifrado para variables sensibles
Cifra/descifra API keys y tokens usando cryptography
"""

from cryptography.fernet import Fernet
from pathlib import Path
import os


class EnvEncryptor:
    """Cifra y descifra variables de entorno sensibles"""
    
    def __init__(self, key_file: str = ".env.key"):
        self.key_file = Path(key_file)
        self.cipher_key = self._load_or_create_key()
        self.cipher = Fernet(self.cipher_key)
    
    def _load_or_create_key(self) -> bytes:
        """Carga la clave de cifrado o la crea si no existe"""
        if self.key_file.exists():
            return self.key_file.read_bytes()
        else:
            key = Fernet.generate_key()
            self.key_file.write_bytes(key)
            os.chmod(self.key_file, 0o400)  # Solo lectura para el propietario
            print(f"🔐 Clave de cifrado creada: {self.key_file}")
            print(f"⚠️  IMPORTANTE: Guarda {self.key_file} en un lugar seguro")
            return key
    
    def encrypt(self, value: str) -> str:
        """Cifra un valor"""
        return self.cipher.encrypt(value.encode()).decode()
    
    def decrypt(self, encrypted_value: str) -> str:
        """Descifra un valor"""
        return self.cipher.decrypt(encrypted_value.encode()).decode()
    
    def encrypt_env_file(self, input_file: str, output_file: str = ".env.encrypted"):
        """Cifra un archivo .env completo"""
        with open(input_file, 'r') as f:
            lines = f.readlines()
        
        encrypted_lines = []
        for line in lines:
            if '=' in line and not line.startswith('#'):
                key, value = line.split('=', 1)
                value = value.strip().rstrip('\n')
                encrypted_value = self.encrypt(value)
                encrypted_lines.append(f"{key}={encrypted_value}\n")
            else:
                encrypted_lines.append(line)
        
        with open(output_file, 'w') as f:
            f.writelines(encrypted_lines)
        
        print(f"✅ Archivo cifrado guardado en: {output_file}")
        return output_file


def load_encrypted_env(env_file: str = ".env.encrypted", key_file: str = ".env.key"):
    """Carga y descifra variables de un archivo .env.encrypted"""
    if not Path(env_file).exists():
        print(f"❌ Archivo {env_file} no encontrado")
        return {}
    
    encryptor = EnvEncryptor(key_file)
    env_vars = {}
    
    with open(env_file, 'r') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#') or '=' not in line:
                continue
            
            key, encrypted_value = line.split('=', 1)
            try:
                decrypted_value = encryptor.decrypt(encrypted_value)
                env_vars[key] = decrypted_value
                os.environ[key] = decrypted_value
            except Exception as e:
                print(f"❌ Error al descifrar {key}: {e}")
    
    return env_vars


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "encrypt":
        encryptor = EnvEncryptor()
        encryptor.encrypt_env_file(".env", ".env.encrypted")
        print("🔐 Variables de entorno cifradas exitosamente")
    else:
        print("Uso: python src/config/encryptor.py encrypt")
