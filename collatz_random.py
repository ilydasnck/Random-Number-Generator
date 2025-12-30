class CollatzRandom:

    
    def __init__(self):
        """CollatzRandom sınıfını başlatır."""
        self.seed_value = None
        self.current_value = None
        self.step_count = 0
        self.max_value = 0
    
    def seed(self, seed_value):

        if seed_value <= 0:
            raise ValueError("Seed değeri pozitif bir tam sayı olmalıdır")
        self.seed_value = seed_value
        self.current_value = seed_value
        self.step_count = 0
        self.max_value = seed_value
    
    def _collatz_step(self, n):

        if n % 2 == 0:
            return n // 2
        else:
            return 3 * n + 1
    
    def _collatz_sequence(self, start_value):

        current = start_value
        steps = 0
        max_val = start_value
        
        while current != 1:
            current = self._collatz_step(current)
            steps += 1
            max_val = max(max_val, current)
        
        return steps, max_val, current
    
    def _generate_random_bits(self, steps, max_value, current_value, bit_length):

        # Rastgelelik için birden fazla faktörü birleştir
        # XOR ve bit kaydırma işlemleri kullanarak karıştırma yapar
        random_seed = (steps ^ max_value) ^ current_value
        random_seed = random_seed ^ (steps << 7) ^ (max_value >> 3)
        random_seed = random_seed ^ (current_value << 11)
        
        # Modüler aritmetik ile bit uzunluğuna göre sınırla
        mask = (1 << bit_length) - 1
        result = random_seed & mask
        
        # Eğer sonuç 0 ise, alternatif bir yöntem kullanır
        if result == 0:
            # Steps ve max_value'yu birleştirme
            combined = (steps * 31 + max_value * 17) % (1 << bit_length)
            if combined == 0:
                combined = 1  
            result = combined
        
        return result
    
    def next_rand(self, bit_uzunlugu):

        if self.seed_value is None:
            raise ValueError("Önce seed() metodu ile bir seed değeri ayarlanmalıdır")
        
        if bit_uzunlugu <= 0:
            raise ValueError("Bit uzunluğu pozitif bir tam sayı olmalıdır")
        
        # Collatz dizisini hesaplama
        steps, max_value, final_value = self._collatz_sequence(self.current_value)
        
        # Rastgele sayı üretme
        random_number = self._generate_random_bits(steps, max_value, self.current_value, bit_uzunlugu)
        
        # Bir sonraki iterasyon için seed'i günceller
        # Yeni seed = mevcut seed + steps + max_value (mod bir büyük sayı)
        self.current_value = (self.current_value + steps + max_value) % (2**31 - 1)
        if self.current_value == 0:
            self.current_value = self.seed_value + 1
        
        return random_number


if __name__ == "__main__":
    import time
    rng = CollatzRandom()
    seed_value = int(time.time() * 1000000) % (2**31 - 1)
    if seed_value == 0:
        seed_value = 1
    rng.seed(seed_value)
    
    rastgele_sayi = rng.next_rand(32)
    
    print(f"Üretilen rastgele sayı: {rastgele_sayi}")

