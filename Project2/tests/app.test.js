const request = require("supertest");
const app = require("../src/app");

describe("Student Management API", () => {

    test("GET / should return API message", async () => {
        const response = await request(app).get("/");

        expect(response.statusCode).toBe(200);
        expect(response.text).toBe("Student Management API is running!");
    });

    test("GET /students should return students", async () => {
        const response = await request(app).get("/students");

        expect(response.statusCode).toBe(200);
        expect(response.body.length).toBeGreaterThan(0);
    });

    test("GET /students/1 should return a student", async () => {
        const response = await request(app).get("/students/1");

        expect(response.statusCode).toBe(200);
        expect(response.body.name).toBe("Sai");
    });

    test("GET invalid student should return 404", async () => {
        const response = await request(app).get("/students/999");

        expect(response.statusCode).toBe(404);
    });

});