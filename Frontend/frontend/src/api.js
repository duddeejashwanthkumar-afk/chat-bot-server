import axios from "axios";

const API = axios.create({
  baseURL: "http://localhost:8000"
});

export const sendQuestion = (message) =>
  API.post("/chat", { message });

export const downloadPDF = (sop_text) =>
  API.post(
    "/generate-pdf",
    { sop_text },
    { responseType: "blob" }
  );