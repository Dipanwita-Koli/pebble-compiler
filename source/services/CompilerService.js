
export async function compileCode(code) {
  const response = await fetch("http://127.0.0.1:5000/api/compile", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({ code })
  });

  let result;

  try {
    result = await response.json();
  } catch {
    throw new Error("Backend returned an invalid response.");
  }

  if (!response.ok) {
    throw new Error(result.message || "Compilation request failed.");
  }

  return result;
}
