fn main() {
    let mut text = String::from("tea");
    let view = &text;
    println!("{view}");
    text.push_str("!");
    println!("{text}");
}
