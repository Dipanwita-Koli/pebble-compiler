import { compileCode } from "./services/compilerService.js";

const sourceCode = document.getElementById("source-code");
const compileButton = document.getElementById("compile-button");
const output = document.getElementById("output");
const errorBox = document.getElementById("error");
const editorMessage = document.getElementById("editor-message");

compileButton.addEventListener("click", async () => {
  const code = sourceCode.value.trim();

  if (!code) {
    output.textContent = "";
    errorBox.textContent = "Please enter some Pebble code.";
    editorMessage.textContent = "Compilation stopped";
    return;
  }

  compileButton.disabled = true;
  compileButton.textContent = "Compiling...";
  output.textContent = "Compiling your code...";
  errorBox.textContent = "";
  editorMessage.textContent = "Sending code to compiler";

  try {
    const result = await compileCode(code);

    if (result.success) {
      output.textContent =
        result.intermediate_code || "Compilation succeeded, but no code was returned.";
      errorBox.textContent = "No errors.";
      editorMessage.textContent = "Compilation successful";
    } else {
      output.textContent = "";
      errorBox.textContent = result.error || "Compilation failed.";
      editorMessage.textContent = "Compilation failed";
    }
  } catch (error) {
    output.textContent = "";
    errorBox.textContent =
      `${error.message}\n\nCheck that the Python backend is running and its API route is /api/compile.`;
    editorMessage.textContent = "Could not reach compiler";
  } finally {
    compileButton.disabled = false;
    compileButton.textContent = "Compile";
  }
});