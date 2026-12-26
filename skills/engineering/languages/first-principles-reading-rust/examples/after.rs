fn main() {
    let mut text = String::from("tea");
    let view = &text;
    text.push_str("!");
    println!("{view}");
    println!("{text}");
}
