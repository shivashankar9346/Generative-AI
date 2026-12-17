import dotenv from "dotenv";
dotenv.config({ override: true });

import { ChatGroq } from "@langchain/groq";
import rl from 'readline/promises'
import { stdout , stdin } from "process";
import { log } from "console";


const readLine = rl.createInterface({
    input:stdin,
    output:stdout
})


const llm = new ChatGroq({
    model: "openai/gpt-oss-120b",
    apiKey: process.env.GROQ_API_KEY
});


while(true){
    let userInput = await readLine.question("Enter your message")

    // const response = await llm.invoke(userInput);
    const response = await llm.stream([
        {
            role: "user",
            content: userInput
        }
    ]);

    // console.log(response);

    for await (const chunk of response){
        // console.log(chunk.content); 
        process.stdout.write(chunk.content)
    }
    

}