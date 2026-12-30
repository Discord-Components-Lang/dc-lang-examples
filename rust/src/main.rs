mod compare;
use compare::normalized;
use serde_json::Value;
use std::{fs, path::Path};

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let root = Path::new(env!("CARGO_MANIFEST_DIR")).parent().unwrap();
    for entry in fs::read_dir(root.join("templates"))? {
        let path = entry?.path();
        if path.extension().is_none_or(|ext| ext != "dc") {
            continue;
        }
        let name = path.file_stem().unwrap().to_str().unwrap();
        let template = fs::read_to_string(root.join(format!("templates/{name}.dc")))?;
        let input: Value =
            serde_json::from_slice(&fs::read(root.join(format!("input/{name}.json")))?)?;
        let payload = dcl::compile(&template)?.render(name, input)?;
        println!("{}", serde_json::to_string_pretty(&payload)?);
        let expected = root.join(format!("expected/{name}.json"));
        if std::env::args().nth(1).as_deref() == Some("--update") {
            fs::write(
                expected,
                format!("{}\n", serde_json::to_string_pretty(&payload)?),
            )?;
        } else {
            let source = dcl::import_file(&expected)?;
            let imported = dcl::compile(&source)?.render("Imported", ())?;
            assert_eq!(normalized(imported), normalized(payload.clone()));
            assert_eq!(
                normalized(payload),
                normalized(serde_json::from_slice::<Value>(&fs::read(expected)?)?),
                "{name}"
            );
        }
    }
    let errors: Vec<Value> = serde_json::from_slice(&fs::read(root.join("errors.json"))?)?;
    for case in errors {
        let name = case["template"].as_str().unwrap();
        let program = dcl::compile(&fs::read_to_string(
            root.join(format!("templates/{name}.dc")),
        )?)?;
        let err = program.render(name, &case["input"]).unwrap_err();
        assert_eq!(err.to_string(), case["error"], "{name}");
    }
    Ok(())
}
