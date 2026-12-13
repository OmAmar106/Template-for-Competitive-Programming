class RSK:
	def __init__(self, n, MOD):
		self.n = n
		self.MOD = MOD
		self.fac = [1] * (n + 1)
		for i in range(1, n + 1):
			self.fac[i] = self.fac[i - 1] * i % MOD
		self._conjugate_cache = {}
		self._hook_cache = {}
		self._tableaux_cache = {}
	def partitions(self, n=None, mx=None):
		# Generate non-increasing integer partitions
		if n is None:
			n = self.n
		if n < 0:
			return
		if n == 0:
			yield []
			return
		if mx is None:
			mx = n
		if mx <= 0:
			return
		q, rem = divmod(n, mx)
		cur = [mx] * q
		if rem:
			cur.append(rem)
		while True:
			yield cur[:]
			k = len(cur) - 1
			while k >= 0 and cur[k] == 1:
				k -= 1
			if k < 0:
				break
			x = cur[k] - 1
			rem = sum(cur[k + 1:]) + 1
			cur = cur[:k] + [x]
			while rem > x:
				cur.append(x)
				rem -= x
			if rem:
				cur.append(rem)
	def is_partition(self, shape):
		# Check whether a sequence is a valid integer partition
		return all(x > 0 for x in shape) and all(shape[i]>=shape[i+1] for i in range(len(shape)-1))
	def size(self, shape):
		# Return the number of cells in a Young diagram
		return sum(shape)
	def width(self, shape):
		# Return the length of the first row
		return shape[0] if shape else 0
	def height(self, shape):
		# Return the number of rows in a Young diagram
		return len(shape)
	def conjugate(self, shape):
		# Return the conjugate partition containing column lengths
		key = tuple(shape)
		if key not in self._conjugate_cache:
			self._conjugate_cache[key] = tuple(sum(x > j for x in shape) for j in range(max(shape, default=0)))
		return list(self._conjugate_cache[key])
	def transpose(self, shape):
		# Return the transpose of a Young diagram
		return self.conjugate(shape)
	def hook_lengths(self, shape):
		# Return the hook length of every cell in a Young diagram
		key = tuple(shape)
		if key not in self._hook_cache:
			heights = self.conjugate(shape)
			self._hook_cache[key] = tuple(
				tuple(shape[i]-j+heights[j]-i-1 for j in range(shape[i]))
				for i in range(len(shape))
			)
		return [list(row) for row in self._hook_cache[key]]
	def durfee_size(self, shape):
		# Return the side length of the largest square fitting inside the diagram
		return sum(x>=i+1 for i,x in enumerate(shape))
	def is_self_conjugate(self, shape):
		# Check whether a partition equals its conjugate
		return tuple(shape)==tuple(self.conjugate(shape))
	def contains(self, shape, other):
		# Check whether the Young diagram of shape contains other
		return all(i<len(shape) and shape[i]>=x for i, x in enumerate(other))
	def standard_tableaux(self, shape):
		# Count standard Young tableaux using the hook-length formula
		key = tuple(shape)
		if key not in self._tableaux_cache:
			n = self.size(shape)
			if n>self.n or not self.is_partition(shape):
				raise ValueError("Invalid partition or size")
			denominator = 1
			for row in self.hook_lengths(shape):
				for h in row:
					denominator = denominator*h%self.MOD
			self._tableaux_cache[key] = (self.fac[n]*pow(denominator,self.MOD-2,self.MOD)%self.MOD)
		return self._tableaux_cache[key]
	def shape_count(self, shape):
		# Count permutations having exactly the specified RSK shape
		f = self.standard_tableaux(shape)
		return f * f % self.MOD
	def count(self, condition):
		# Count permutations whose RSK shape satisfies a predicate
		ans = 0
		for shape in self.partitions():
			if condition(shape):
				ans = (ans + self.shape_count(shape)) % self.MOD
		return ans
	def count_shape_distribution(self):
		# Return permutation counts for every partition of n
		return {tuple(s): self.shape_count(s) for s in self.partitions()}
	def count_lis_distribution(self):
		# Return counts grouped by exact LIS length
		ans = [0] * (self.n + 1)
		for s in self.partitions():
			k = self.width(s)
			ans[k] = (ans[k] + self.shape_count(s)) % self.MOD
		return ans
	def count_lds_distribution(self):
		# Return counts grouped by exact LDS length
		ans = [0] * (self.n + 1)
		for s in self.partitions():
			k = self.height(s)
			ans[k] = (ans[k] + self.shape_count(s)) % self.MOD
		return ans
	def count_lis(self, k):
		# Count permutations with LIS exactly k
		return self.count(lambda s: self.width(s) == k)
	def count_lis_at_most(self, k):
		# Count permutations with LIS at most k
		return self.count(lambda s: self.width(s) <= k)
	def count_lis_at_least(self, k):
		# Count permutations with LIS at least k
		return self.count(lambda s: self.width(s) >= k)
	def count_lds(self, k):
		# Count permutations with LDS exactly k
		return self.count(lambda s: self.height(s) == k)
	def count_lds_at_most(self, k):
		# Count permutations with LDS at most k
		return self.count(lambda s: self.height(s) <= k)
	def count_lds_at_least(self, k):
		# Count permutations with LDS at least k
		return self.count(lambda s: self.height(s) >= k)
	def count_lis_lds(self, lis, lds):
		# Count permutations with exact LIS and LDS lengths
		return self.count(lambda s: self.width(s) == lis and self.height(s) == lds)
	def count_lis_lds_at_most(self, lis, lds):
		# Count permutations satisfying upper bounds on LIS and LDS
		return self.count(lambda s: self.width(s) <= lis and self.height(s) <= lds)
	def count_lis_lds_at_least(self, lis, lds):
		# Count permutations satisfying lower bounds on LIS and LDS
		return self.count(lambda s: self.width(s) >= lis and self.height(s) >= lds)
	def greene_increasing(self, shape, t):
		# Return maximum union size of t disjoint increasing subsequences
		return sum(shape[:t])
	def greene_decreasing(self, shape, t):
		# Return maximum union size of t disjoint decreasing subsequences
		return sum(self.conjugate(shape)[:t])
	def verify(self):
		# Verify that the sum of squared tableau counts equals n!
		return sum(self.shape_count(s) for s in self.partitions()) % self.MOD == self.fac[self.n]
