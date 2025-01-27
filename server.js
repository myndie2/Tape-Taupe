// Le port d'´ecoute de notre serveur. Si plusieurs personnes utilisent le m^eme Raspberry,
 // ou que vous voulez avoir plusieurs applications qui tournent sur le m^eme Raspberry,
 // modifiez sa valeur.
 const PORT = 3000;
 // "require" est l'´equivalent du "import" de Python
 const express = require('express');
 const sqlite3 = require('sqlite3').verbose();
 const fs = require('fs');
 const path = require('path');
 const { exec } = require('child_process');
 const multer = require('multer');
 // Initialize the Express application
 const app = express();
 app.use(express.json()); // Middleware to parse JSON
 app.listen(PORT, () => {
 console.log(`Server running on port ${PORT}`);
});
 app.get('/', (req, res) => {
 console.log("Hello world, bienvenue sur le serveur de <votre_nom>! " +
 "Ce message est visible c^ot´e serveur.");
 res.json({
 response: `Voila une r´eponse JSON envoy´ee par le serveur vers le client!`,
 information: "Vous pouvez renseiger ce que vous souhaitez ici",
 exemple : {
 liste_de_nombres : [ 1, 42, 3,-200],
 autre_liste : ["Test", 1024, {}]
 }
 });
 });
 // Connect to the SQLite database
 const db = new sqlite3.Database('./my_DB.db', (err) => {
    if (err) {
    return console.error(err.message);
    }
    console.log('Connected to the SQlite database.');
    });
    // Create a table (if not already existing)
    db.run(`CREATE TABLE IF NOT EXISTS dweets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    thing TEXT,
    content TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )`);
// Endpoint to store a dweet
app.post('/dweet/for/:thing', (req, res) => {
    const { thing } = req.params;
    const content = JSON.stringify(req.body); // Convert JSON content to a string to store in DB
    db.run(`INSERT INTO dweets (thing, content) VALUES (?, ?)`, [thing, content], function(err) {
    if (err) {
    return console.error(err.message);
    }
    res.send({ message: `dweets stored for ${thing}`, id: this.lastID, response: "" });
    });
    });
    // Endpoint to retrieve dweets for a thing
    app.get('/get/dweets/for/:thing', (req, res) => {
    const { thing } = req.params;
    db.all(`SELECT * FROM dweets WHERE thing = ? ORDER BY id DESC`, [thing], (err, rows) => {
    if (err) {
    return console.error(err.message);
    }
    res.json({ thing: thing, response: {dweets: rows} });
    });
    });