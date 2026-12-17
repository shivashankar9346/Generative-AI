import getLlmResponse from "./src/llm.js"

let prompt = "what is gen ai"

 let response = await getLlmResponse(prompt)
 console.log(response);
 