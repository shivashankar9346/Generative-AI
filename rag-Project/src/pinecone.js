import dotenv from "dotenvl"

dotenv.config();

import { Pinecone } from '@pinecone-database/pinecone';

const pc = new Pinecone({
    apiKey: process.env.PINECONE_API_KEY
}); // reads PINECONE_API_KEY

await pc.indexes.create({
    name: 'company-policy',
    schema: {
        fields: {
            chunk_text: {
                type: 'string',
                fullTextSearch: { language: 'en' },
                embed: {}
            },
        },
    },
    waitUntilReady: true,
    suppressConflicts: true,
});

const index = pc.index({ name: 'company-policy', namespace: '__default__' });