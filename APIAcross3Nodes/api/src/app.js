const express = require("express");
const app = express();

app.use(express.json());

app.get("/", (req, res) => {
    res.json({
        message: "API is running behind NGINX",
        instance: process.env.INSTANCE_ID
    });
});

app.use("/users", require("./routes/users"));
app.use("/games", require("./routes/games"));
app.use("/trades", require("./routes/trades"));

app.listen(3000, () => {
    console.log("API running on port 3000");
});
