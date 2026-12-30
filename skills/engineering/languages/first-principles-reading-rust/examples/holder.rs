struct View<'a>(&'a String);

fn main() {
    let mut text = String::from("tea");
    let view = View(&text);
    println!("{}", view.0);
    text.push_str("!");
    println!("{text}");
}
