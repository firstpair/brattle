#[inline(never)]
pub fn get(s: &[u8], i: usize) -> u8 {
    if i + 1 > s.len() { return 0; }
    unsafe { *s.get_unchecked(i) }
}
fn main() {
    let all = [77u8, 1, 2, 3];
    let part = &all[1..];
    println!("inside {} {}, past the end {}", get(part, 0), get(part, 2), get(part, 3));
    println!("largest usize: {}", get(part, std::hint::black_box(usize::MAX)));
}
