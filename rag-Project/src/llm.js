import dotenv from "dotenv"
dotenv.config({ override: true })
import { ChatGroq } from "@langchain/groq"

const llm = new ChatGroq({
    model: "openai/gpt-oss-120b",
    temperature : 0,
    apiKey:process.env.GROQ_API_KEY
})
let getLlmResponse = async(prompt)=>{

    const aiMsg = await llm.invoke(prompt)
    return aiMsg;
}
export default getLlmResponse;