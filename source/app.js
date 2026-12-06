
import { compileCode } from "./services/CompilerService.js";

const sourceCode = document.getElementById("source-code");
const compileButton = document.getElementById("compile-button");
const output = document.getElementById("output");
const errorBox = document.getElementById("error");
const editorMessage = document.getElementById("editor-message");
const programOutput = document.getElementById("program-output");

compileButton.addEventListener("click", async () => {
  const code = sourceCode.value.trim();

  if (!code) {
    output.textContent = "";
    programOutput.textContent = "";
    errorBox.textContent = "Please enter some Pebble code.";
    editorMessage.textContent = "Compilation stopped";
    return;
  }

  compileButton.disabled = true;
  compileButton.textContent = "Compiling...";

  output.textContent = "Generating intermediate code...";
  programOutput.textContent = "Executing program...";
  errorBox.textContent = "";
  editorMessage.textContent = "Sending code to compiler";

  try {
    const result = await compileCode(code);

    if (result.status === "success") {
      output.textContent = Array.isArray(result.three_address_code)
        ? result.three_address_code.join("\n")
        : result.three_address_code || "No intermediate code generated.";

      programOutput.textContent = Array.isArray(result.program_output)
        ? result.program_output.join("\n")
        : result.program_output ?? "No program output.";

      errorBox.textContent = "No errors.";
      editorMessage.textContent = "Compilation successful";
    } else {
      output.textContent = "";
      programOutput.textContent = "";
      errorBox.textContent = result.message || "Compilation failed.";
      editorMessage.textContent = "Compilation failed";
    }
  } catch (error) {
    output.textContent = "";
    programOutput.textContent = "";
    errorBox.textContent =
      `${error.message}\n\nCheck that the Python backend is running and its API route is /api/compile.`;
    editorMessage.textContent = "Could not reach compiler";
  } finally {
    compileButton.disabled = false;
    compileButton.textContent = "Compile";
  }
});
