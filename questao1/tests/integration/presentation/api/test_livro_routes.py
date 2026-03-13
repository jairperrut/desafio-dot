class TestAPIEndpoints:
    
    def test_root_endpoint(self, client):
        response = client.get("/")
        
        assert response.status_code == 200
        data = response.json()
        assert "mensagem" in data
        assert "versao" in data
    
    def test_health_check(self, client):
        response = client.get("/health")
        
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"
    
    def test_cadastrar_livro_via_api(self, client):
        livro_data = {
            "titulo": "Test Driven Development",
            "autor": "Kent Beck",
            "data_publicacao": "2002-11-18",
            "resumo": "Um guia prático sobre desenvolvimento orientado a testes."
        }
        
        response = client.post("/livros", json=livro_data)
        
        assert response.status_code == 201
        data = response.json()
        assert data["titulo"] == livro_data["titulo"]
        assert "id" in data
    
    def test_cadastrar_livro_invalido(self, client):
        livro_data = {
            "titulo": "",
            "autor": "Autor",
            "data_publicacao": "2020-01-01",
            "resumo": "Resumo curto"
        }
        
        response = client.post("/livros", json=livro_data)
        
        assert response.status_code == 422
    
    def test_listar_livros_via_api(self, client):
        response = client.get("/livros")
        
        assert response.status_code == 200
        assert isinstance(response.json(), list)
    
    def test_buscar_livros_via_api(self, client):
        livro_data = {
            "titulo": "Refactoring",
            "autor": "Martin Fowler",
            "data_publicacao": "1999-07-08",
            "resumo": "Um guia sobre refatoração de código."
        }
        client.post("/livros", json=livro_data)
        
        response = client.get("/livros/buscar?titulo=Refactoring")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data) > 0
        assert "Refactoring" in data[0]["titulo"]
    
    def test_buscar_sem_parametros(self, client):
        response = client.get("/livros/buscar")
        
        assert response.status_code == 400
    
    def test_obter_livro_via_api(self, client):
        livro_data = {
            "titulo": "Design Patterns",
            "autor": "Gang of Four",
            "data_publicacao": "1994-10-31",
            "resumo": "Padrões de design de software orientado a objetos."
        }
        cadastro_response = client.post("/livros", json=livro_data)
        livro_id = cadastro_response.json()["id"]
        
        response = client.get(f"/livros/{livro_id}")
        
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == livro_id
        assert data["titulo"] == livro_data["titulo"]
    
    def test_obter_livro_inexistente(self, client):
        response = client.get("/livros/99999")
        
        assert response.status_code == 404
