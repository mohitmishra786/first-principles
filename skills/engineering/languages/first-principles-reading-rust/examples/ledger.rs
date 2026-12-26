use std::cell::{BorrowMutError, RefCell};
use std::rc::Rc;

fn add(total: &RefCell<i32>, amounts: &[i32]) -> Result<(), BorrowMutError> {
    let mut guard = total.try_borrow_mut()?;
    for value in amounts.iter() {
        *guard += *value;
    }
    Ok(())
}

fn main() -> Result<(), BorrowMutError> {
    let total = Rc::new(RefCell::new(1));
    let reader = Rc::clone(&total);
    let guard = reader.borrow();
    assert!(add(&total, &[2, 3]).is_err());
    println!("busy");
    drop(guard);
    add(&total, &[2, 3])?;
    println!("{}", total.borrow());
    Ok(())
}
