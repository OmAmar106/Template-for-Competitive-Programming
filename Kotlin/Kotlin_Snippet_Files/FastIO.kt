//Kotlin Heroes Template
import java.io.BufferedReader
import java.io.InputStreamReader
import java.io.BufferedWriter
import java.io.OutputStreamWriter
import java.util.StringTokenizer
import kotlin.math.*
import kotlin.random.Random

private const val MOD = 1_000_000_007L
private val RANDOM = Random.nextLong()

private class FastScanner {
	private val reader = BufferedReader(InputStreamReader(System.`in`))
	private var st = StringTokenizer("")
	fun next(): String {
		while (!st.hasMoreTokens()) {
			val line = reader.readLine() ?: throw NoSuchElementException("Unexpected EOF")
			st = StringTokenizer(line)
		}
		return st.nextToken()
	}
	fun nextInt(): Int = next().toInt()
	fun nextLong(): Long = next().toLong()
	fun nextDouble(): Double = next().toDouble()
	fun nextLine(): String = reader.readLine()
	fun nextIntArray(n: Int): IntArray = IntArray(n) { nextInt() }
	fun nextLongArray(n: Int): LongArray = LongArray(n) { nextLong() }
	fun nextIntList(n: Int): MutableList<Int> = MutableList(n) { nextInt() }
}

private val fs = FastScanner()
private val out = StringBuilder()
private fun II() = fs.nextInt()
private fun IL() = fs.nextLong()
private fun ID() = fs.nextDouble()
private fun SI() = fs.next()
private fun LII(n: Int) = fs.nextIntArray(n)
private fun LIL(n: Int) = fs.nextLongArray(n)

private fun gcd(a: Long, b: Long): Long {
	var x = a
	var y = b
	while (y != 0L) {
		val t = x % y
		x = y
		y = t
	}
	return x
}
private fun lcm(a: Long, b: Long): Long = a / gcd(a, b) * b
private fun w(x: Long): Long = x xor RANDOM
private fun chmin(a: Long, b: Long) = minOf(a, b)
private fun chmax(a: Long, b: Long) = maxOf(a, b)

// Template : https://github.com/OmAmar106/Template-for-Competetive-Programming

private fun solve() {
	var n = II()
	var L = LII(n)

}

fun main() {
	val t = II()
	repeat(t) {
		solve()
	}
}
