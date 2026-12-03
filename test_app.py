import pytest
import app as flask_app


@pytest.fixture
def client():
    """Configura un cliente de pruebas y reinicia el estado antes de cada test."""
    flask_app.app.config["TESTING"] = True

    # Reiniciar las tareas a un estado limpio y predecible en cada prueba
    flask_app.tareas = [
        {"id": 1, "texto": "Tarea de prueba 1", "completada": False},
        {"id": 2, "texto": "Tarea de prueba 2", "completada": True},
    ]
    flask_app.contador_id = 3

    with flask_app.app.test_client() as client:
        yield client


def test_pagina_inicio_carga_correctamente(client):
    respuesta = client.get("/")
    assert respuesta.status_code == 200
    assert "Tarea de prueba 1" in respuesta.get_data(as_text=True)


def test_agregar_tarea_valida(client):
    respuesta = client.post(
        "/agregar",
        data={"tarea": "Comprar pan"},
        follow_redirects=True,
    )
    assert respuesta.status_code == 200
    assert len(flask_app.tareas) == 3
    assert flask_app.tareas[-1]["texto"] == "Comprar pan"
    assert flask_app.tareas[-1]["completada"] is False


def test_no_agregar_tarea_vacia(client):
    client.post("/agregar", data={"tarea": "   "}, follow_redirects=True)
    assert len(flask_app.tareas) == 2


def test_completar_y_deshacer_tarea(client):
    # Cambiar tarea 1 de False a True
    client.get("/completar/1", follow_redirects=True)
    assert flask_app.tareas[0]["completada"] is True

    # Cambiar tarea 1 de vuelta a False
    client.get("/completar/1", follow_redirects=True)
    assert flask_app.tareas[0]["completada"] is False


def test_eliminar_tarea(client):
    respuesta = client.get("/eliminar/1", follow_redirects=True)
    assert respuesta.status_code == 200
    assert len(flask_app.tareas) == 1
    assert all(t["id"] != 1 for t in flask_app.tareas)