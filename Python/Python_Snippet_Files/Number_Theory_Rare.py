def memodict(f):
	class memodict(dict):
		def __missing__(self, key):
			ret = self[key] = f(key)
			return ret
	return memodict().__getitem__

def pollard_rho(n):
	# works upto 1e18
	if (n == 1):
		return n
	if (n % 2 == 0):
		return 2
	for _ in range(50):
		x = random.randint(2,n-1)
		c = random.randint(1,n-1)
		y = x
		d = 1
		while (d == 1):
			x = (pow(x, 2, n) + c + n)%n
			y = (pow(y, 2, n) + c + n)%n
			y = (pow(y, 2, n) + c + n)%n
			d = gcd(abs(x - y), n)
			if (d == n):
				break
		if d!=1 and d!=n:
			return n

	return None

def miller_pollard_rho(n):
	# returns a random factor of n, works upto 1e18
	if n&1==0:return 2
	if n%3==0:return 3
	s = ((n-1)&(1-n)).bit_length() - 1
	d = n>>s
	for a in [2, 325, 9375, 28178, 450775, 9780504, 1795265022]:
		p = pow(a, d, n)
		if p == 1 or p == n - 1 or a % n == 0:continue
		for _ in range(s):
			prev = p
			p = (p * p) % n
			if p == 1:return gcd(prev - 1, n)
			if p == n - 1:break
		else:
			for i in range(2, n):
				x, y = i, (i * i + 1) % n
				f = gcd(abs(x - y), n)
				while f == 1:
					x, y = (x * x + 1) % n, (y * y + 1) % n
					y = (y * y + 1) % n
					f = gcd(abs(x - y), n)
				if f != n:return f
	return n

@memodict
def prime_factors_large(n):
	# returns prime factor in n^(1/4) but is probablistic
	if n <= 1:return Counter()
	f = miller_pollard_rho(n) #pollard_rho is another option
	return Counter([n]) if f == n else prime_factors_large(f) + prime_factors_large(n // f)

def discrete_log(a, b, mod):
	# returns smalest x such that pow(a,x,mod) = b
	# given gcd(a,mod)==1
	n = int(mod**0.5) + 1
	tiny_step, e = {}, 1
	for j in range(1, n + 1):
		e = e * a % mod
		if e == b:
			return j
		tiny_step[b * e % mod] = j
	factor = e
	for i in range(2, n + 2):
		e = e * factor % mod
		if e in tiny_step:
			j = tiny_step[e]
			return n * i - j if pow(a, n * i - j, mod) == b else None
	return None

def extended_gcd(a, b):
	# returns gcd(a, b), s, r s.t. a * s + b * r == gcd(a, b)
	s, old_s = 0, 1
	r, old_r = b, a
	while r:
		q = old_r // r
		old_r, r = r, old_r - q * r
		old_s, s = s, old_s - q * s
	return old_r, old_s, (old_r - old_s * a) // b if b else 0

def composite_crt(b, m):
	# returns x s.t. x = b[i] (mod m[i]) for all i
	x, m_prod = 0, 1
	for bi, mi in zip(b, m):
		g, s, _ = extended_gcd(m_prod, mi)
		if ((bi - x) % mi) % g:
			return None
		x += m_prod * (s * ((bi - x) % mi) // g)
		m_prod = (m_prod * mi) // gcd(m_prod, mi)
	return x % m_prod

def phi(n):
	ph = [i if i & 1 else i // 2 for i in range(n + 1)]
	for i in range(3,n+1,2):
		if ph[i]==i:
			for j in range(i,n+1,i):
				ph[j] = (ph[j]//i)*(i-1)
	return ph

def phi_large(val,prime_factors):
	# phi(n) = x*(mul(1-(1/p)) over all p)
	ans = val
	for i in prime_factors:
		if val%i==0:
			ans -= (ans//i)
	return ans

def mobius_sieve(N):
	# 1 if n==1
	# 0 if n has a squared prime factor
	# (-1)^k if n is a factor of k distinct primes
	mu = [0]*(N+1)
	mu[1] = 1
	is_comp = [False]*(N+1)
	primes = []
	for i in range(2,N+1):
		if not is_comp[i]:
			primes.append(i)
			mu[i] = -1
		for p in primes:
			ip = i*p
			if ip>N:
				break
			is_comp[ip] = True
			if i%p==0:
				mu[ip] = 0
				break
			mu[ip] = -mu[i]
	return mu

def mobius_invert(g, N, mu):
	# if g(n) = sum f(d) over all d|n
	# then f(n) = sum mu(n//d)*g(d) over all d|n
	f = [0]*(N+1)
	for d in range(1,N+1):
		if g[d]==0:
			continue
		for m in range(d,N+1,d):
			f[m] += mu[m//d]*g[d]
	return f
