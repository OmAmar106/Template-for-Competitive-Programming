def tonelli_shanks(a,p):
	# returns x for x^2 = a (mod p)
	# assert a % p != 0
	# assert p > 2
	q = p-1
	s = 0
	while q%2==0:
		q //= 2
		s += 1
	# assert s > 0
	if pow(a,(p-1)//2,p)!=1:
		return []
	z = 2
	while pow(z,(p-1)//2,p)!=p-1:
		z += 1
		# assert z < p
	c = pow(z,q,p)
	r = pow(a,(q+1)//2,p)
	t = pow(a,q,p)
	while t!=1:
		i = 1
		while i<s and pow(t,1<<i,p)!=1:
			i += 1
		# assert i < s
		b = pow(c,1<<(s-i-1),p)
		r = r*b%p
		t = t*b*b%p
		c = b*b%p
		s = i
	return sorted([r,p-r])

def generalized_tonelli_shanks(a,p,k):
	# returns x for x^2 = a (mod p^k)
	# assert a % p != 0
	# assert p > 2
	# assert k > 0
	ans = []
	m = p**k
	d = pow(a,(m-2*m//p+1)//2,m)
	for x in tonelli_shanks(a,p):
		ans.append(pow(x,m//p,m)*d%m)
	return sorted(ans)

def discrete_sqrt_2(a, k):
	# returns x for x^2 = a (mod 2^k)
	# assert k > 0
	# assert a > 0
	if k==1:
		return [1]
	if a%8!=1:
		return []
	ans = set()
	for x in [1,3]:
		for i in range(3,k):
			j = ((x*x-a)//(1<<i)%2+2)%2
			x = x+j*(1<<(i-1))
		ans.add(x)
		ans.add((1<<k)-x)
	return sorted(list(ans))

def discrete_sqrt_zero(p, k):
	# returns x for x^2 = 0 (mod p^k)
	# assert p > 1
	# assert k > 0
	x = p**((k+1)//2)
	return [x*i for i in range((p**k)//x)]

def discrete_sqrt_prime(a,p,k):
	# returns x for x^2 = a (mod p^k)
	# assert p > 1
	# assert k > 0
	if a==0:
		return discrete_sqrt_zero(p,k)
	q,s = a,0
	while q%p==0:
		q //= p
		s += 1
	if s==0:
		if p==2:
			return discrete_sqrt_2(a,k)
		return generalized_tonelli_shanks(a,p,k)
	if s%2!=0:
		return []
	xq = discrete_sqrt_prime(q,p,k)
	x0 = p**(s//2)
	d = p**max((k+1)//2,k-s//2-(1 if p==2 else 0))
	ans = set()
	for i in range((p**k)//d):
		for x in xq:
			ans.add((x0+i*d)*x%(p**k))
	return sorted(list(ans))

def discrete_sqrt(a,m):
	# returns x for x^2 = a (mod m)
	# assert m > 0
	def _ex_gcd(a,b):
		# returns (g,x,y) such that ax+by = g = gcd(a,b)
		x,xp = 1,0
		y,yp = 0,1
		while b!=0:
			q = a//b
			a,b = b,a-q*b
			x,xp = xp,x-q*xp
			y,yp = yp,y-q*yp
		return (a,x,y)
	ans = [0]
	mans = 1
	fm = []
	i = 2
	while i*i<=m:
		if m%i:
			i += 1
			continue
		fm.append(i)
		m //= i
	if m>1:
		fm.append(m)
	it = 0
	while it<len(fm):
		jt = it
		while jt<len(fm) and fm[jt]==fm[it]:
			jt += 1
		p = fm[it]
		k = jt-it
		pk = p**k
		x = discrete_sqrt_prime(a%pk,p,k)
		g,x1,_ = _ex_gcd(mans,pk)
		# assert g == 1
		nans = []
		for r0 in ans:
			for r1 in x:
				nans.append((r0+x1*(r1-r0)%pk*mans)%(mans*pk))
		ans = nans
		mans *= pk
		it = jt
	return sorted(ans)

def jacobi(a,MOD):
	# returns jacobi symbol
	# 0: MOD divides a
	# 1: if a is a non zero square mod MOD
	# -1 if it isn't a square
	n,t = MOD,1
	while a:
		while not a & 1:
			a >>= 1
			if n&7==3 or n&7==5:
				t = -t
		a,n = n,a
		if a&3==3 and n&3==3:
			t = -t
		a %= n
	return t if n==1 else 0

def is_square(a,MOD):
	return jacobi(a,MOD)!=-1

def lucy_dp(n):
	# return small[v] = pi(v), large[i] = pi(n // i)
	r = math.isqrt(n)
	small = [v-1 for v in range(r+1)]
	large = [0] + [n//i-1 for i in range(1,r+1)]
	for p in range(2,r+1):
		if small[p]==small[p-1]:
			continue
		pc = small[p-1]
		q = p*p
		for i in range(1,min(r,n//q)+1):
			d = i*p
			large[i] -= (large[d] if d<=r else small[n//d])-pc
		for v in range(r,q-1,-1):
			small[v] -= small[v//p]-pc
	return small, large
