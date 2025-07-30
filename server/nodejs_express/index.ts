// used for Dexie compatibility
const setGlobalVars = require("indexeddbshim");
(global as any).window = global;
setGlobalVars();
(window.indexedDB as any).__setConfig({
    checkOrigin: false,
});

import express from "express";
const bodyParser = require("body-parser");
const jsonParser = bodyParser.json();

import Dexie from "dexie";


const app = express();


// Use to proxy another api
// const { createProxyMiddleware } = require("http-proxy-middleware");
// app.use(
//     "/assets",
//     createProxyMiddleware({
//         target: "https://example.com/someapi",
//         changeOrigin: true,
//     })
// );


interface IUser {
    id?: number;
    name: string;
}

class HackathonDatabase extends Dexie {
    users!: Dexie.Table<IUser, number>;


    constructor() {
        super("HackathonDatabase");
        this.version(1).stores({
            users: "id,name",
        });
    }
}

const db = new HackathonDatabase();

app.put("/users/:userId", jsonParser, async function (req, res) {
    const { userId } = req.params;
    const { name } = req.body;
    await db.users.put({ id: parseInt(userId), name });

    res.send(userId);
});

app.get("/users/:userId", async (req, res) => {
    const { userId } = req.params;
    res.send(await db.users.get(parseInt(userId)));
});

app.listen(3001, () => {
    console.log("The application is listening on port 3001!!");
});
