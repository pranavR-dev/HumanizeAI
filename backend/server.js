const express = require("express");
const cors = require("cors");
const { spawn } = require("child_process");
const path = require("path");
require("dotenv").config();

const app = express();

app.use(cors());
app.use(express.json({ limit: "1mb" }));

// Health check
app.get("/", (req, res) => {
    res.send("HumanizeAI Backend is Running!");
});

// Humanize API
app.post("/humanize", (req, res) => {
    const { text } = req.body;

    if (typeof text !== "string" || !text.trim()) {
        return res.status(400).json({
            success: false,
            error: "Please enter valid text."
        });
    }

    const pythonFile = path.join(
        __dirname,
        "../engine/run.py"
    );

    const python = spawn(
        process.env.PYTHON_PATH || "python",
        [pythonFile]
    );

    let output = "";
    let errorOutput = "";
    let responded = false;

    const timeout = setTimeout(() => {
        python.kill();

        if (!responded) {
            responded = true;
            res.status(504).json({
                success: false,
                error: "Text processing timed out."
            });
        }
    }, 30000);

    python.stdout.on("data", (data) => {
        output += data.toString();
    });

    python.stderr.on("data", (data) => {
        errorOutput += data.toString();
    });

    python.on("error", (error) => {
        clearTimeout(timeout);

        if (!responded) {
            responded = true;
            res.status(500).json({
                success: false,
                error: "Could not start Python: " + error.message
            });
        }
    });

    python.on("close", (code) => {
        clearTimeout(timeout);

        if (responded) return;

        responded = true;

        try {
            const result = JSON.parse(output);

            if (code !== 0 || !result.success) {
                return res.status(500).json({
                    success: false,
                    error: result.error || errorOutput || "Processing failed."
                });
            }

            res.json(result);

        } catch (error) {
            res.status(500).json({
                success: false,
                error: "Invalid response from Python engine."
            });
        }
    });

    python.stdin.write(JSON.stringify({ text }));
    python.stdin.end();
});

// Start server
const PORT = process.env.PORT || 5000;

app.listen(PORT, () => {
    console.log(`HumanizeAI running at http://localhost:${PORT}`);
});