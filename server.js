import express from "express";
import fetch from "node-fetch";
import cors from "cors";

const app = express();
app.use(cors());
app.use(express.json());

async function loginPlugField() {
    const response = await fetch("https://wdg.plugfield.com.br/api/auth/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            email: "jleite@gdmseeds.com",
            password: "b72a02",
            api_key: "zypaq5RfjY12QTxAwpJyv6uIK8XiqyiS1oUyX7Ah"
        })
    });

    const data = await response.json();
    return data.token;
}

app.get("/api/atividades", async (req, res) => {
    try {
        const token = await loginPlugField();

        if (!token) {
            return res.status(500).json({ erro: "Falha ao autenticar na PlugField" });
        }

        const response = await fetch("https://wdg.plugfield.com.br/api/v1/activities", {
            method: "GET",
            headers: { 
                "Authorization": "Bearer " + token,
                "Accept": "application/json"
            }
        });

        const dados = await response.json();
        res.json(dados);

    } catch (error) {
        res.status(500).json({
            erro: "Erro ao buscar dados",
            detalhe: error.toString()
        });
    }
});

app.listen(3000, () => {
    console.log("Servidor rodando em: http://localhost:3000");
});
