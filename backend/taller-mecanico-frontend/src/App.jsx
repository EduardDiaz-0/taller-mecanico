import { useState, useEffect } from "react";
import axios from "axios";
import ClienteForm from "./components/ClienteForm";
import VehiculoForm from "./components/VehiculoForm";
import "./App.css";

function App() {
  const [clientes, setClientes] = useState([]);
  const [vehiculos, setVehiculos] = useState([]);
  const [tabActiva, setTabActiva] = useState("clientes");

  const cargarClientes = async () => {
    const res = await axios.get("http://localhost:8000/clientes/");
    setClientes(res.data);
  };

  const cargarVehiculos = async () => {
    const res = await axios.get("http://localhost:8000/vehiculos/");
    setVehiculos(res.data);
  };

  const eliminarCliente = async (id) => {
    if (!confirm("Eliminar cliente y sus vehiculos?")) return;
    await axios.delete(`http://localhost:8000/clientes/${id}`);
    cargarClientes();
    cargarVehiculos();
  };

  const eliminarVehiculo = async (placa) => {
    if (!confirm("Eliminar vehiculo?")) return;
    await axios.delete(`http://localhost:8000/vehiculos/${placa}`);
    cargarVehiculos();
  };

  useEffect(() => {
    cargarClientes();
    cargarVehiculos();
  }, []);

  return (
    <main className="contenedor">
      <header>
        <h1>Taller Mecanico</h1>
        <h2>Sistema de Gestion de Clientes y Vehiculos</h2>
      </header>

      <div className="tabs">
        <button
          className={tabActiva === "clientes" ? "tab activa" : "tab"}
          onClick={() => setTabActiva("clientes")}
        >
          Clientes
        </button>
        <button
          className={tabActiva === "vehiculos" ? "tab activa" : "tab"}
          onClick={() => setTabActiva("vehiculos")}
        >
          Vehiculos
        </button>
      </div>

      {tabActiva === "clientes" && (
        <>
          <section aria-labelledby="registro-cliente">
            <h3 id="registro-cliente">Registrar Nuevo Cliente</h3>
            <ClienteForm onClienteCreado={cargarClientes} />
          </section>

          <section aria-labelledby="lista-clientes">
            <h3 id="lista-clientes">Lista de Clientes</h3>
            <table>
              <thead>
                <tr><th>ID</th><th>Nombre</th><th>Telefono</th><th>Email</th><th>Acciones</th></tr>
              </thead>
              <tbody>
                {clientes.length === 0 ? (
                  <tr><td colSpan="5">No hay clientes registrados</td></tr>
                ) : (
                  clientes.map((c) => (
                    <tr key={c.id}>
                      <td>{c.id}</td>
                      <td>{c.nombre}</td>
                      <td>{c.telefono || "-"}</td>
                      <td>{c.email || "-"}</td>
                      <td><button onClick={() => eliminarCliente(c.id)}>Eliminar</button></td>
                    </tr>
                  ))
                )}
              </tbody>
            </table>
          </section>
        </>
      )}

      {tabActiva === "vehiculos" && (
        <>
          <section aria-labelledby="registro-vehiculo">
            <h3 id="registro-vehiculo">Registrar Nuevo Vehiculo</h3>
            <VehiculoForm onVehiculoCreado={cargarVehiculos} />
          </section>

          <section aria-labelledby="lista-vehiculos">
            <h3 id="lista-vehiculos">Lista de Vehiculos</h3>
            <table>
              <thead>
                <tr><th>Placa</th><th>Marca</th><th>Modelo</th><th>Cliente ID</th><th>Acciones</th></tr>
              </thead>
              <tbody>
                {vehiculos.length === 0 ? (
                  <tr><td colSpan="5">No hay vehiculos registrados</td></tr>
                ) : (
                  vehiculos.map((v) => (
                    <tr key={v.placa}>
                      <td>{v.placa}</td>
                      <td>{v.marca}</td>
                      <td>{v.modelo}</td>
                      <td>{v.cliente_id}</td>
                      <td><button onClick={() => eliminarVehiculo(v.placa)}>Eliminar</button></td>
                    </tr>
                  ))
                )}
              </tbody>
            </table>
          </section>
        </>
      )}
    </main>
  );
}

export default App;
