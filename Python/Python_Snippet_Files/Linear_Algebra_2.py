def interpolate(x,y):
	# given n points [xi,y(xi)]
	# returns the coefficients c0...ck
	# such that y = sum of ci*(x^i)
	n = len(x)
	for k in range(n-1):
		for i in range(k+1,n):
			# y[i] = (y[i]-y[k])/(x[i]-x[k])
			y[i] = (y[i]-y[k])*pow(x[i]-x[k],-1,MOD) %MOD
	res, tmp = [0]*n, [0]*n
	tmp[0] = 1
	last = 0
	for k in range(n):
		for i in range(n):
			res[i] = (res[i]+y[k]*tmp[i])%MOD
			last,tmp[i] = tmp[i],last
			tmp[i] -= last*x[k]
	return res

def lagrange_bad(y):
	# expects k+3 points of the form [y(xi)] with atmost one
	# point with error, returns index of that point
	n = len(y)
	sm = n*(n-1)//2
	f = s = 0
	fac = [1]*n
	for i in range(1,n):
		fac[i] = fac[i-1]*i %MOD
	for i in range(len(y)):
		d = pow(fac[i]*fac[n-1-i],-1, MOD)
		if (n-1-i)&1:
			d = -d
		f = (f+y[i]*d)%MOD
		s = (s+y[i]*d*(i-sm))%MOD
	return (s*pow(f,-1,MOD)+sm)%MOD
