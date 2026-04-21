import { useState } from "react";
import axios from "axios";

function VehiculoForm({ onVehiculoCreado }) {
  const [formData, setFormData] = useState({
    placa: "",
    marca: "",
    modelo: "",
    cliente_id: "",
  });

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await axios.post("http://localhost:8000/vehiculos/", {
        ...formData,
        cliente_id: parseInt(formData.cliente_id),
      });
      alert("Vehiculo registrado con exito");
      setFormData({ placa: "", marca: "", modelo: "", cliente_id: "" });
      if (onVehiculoCreado) onVehiculoCreado();
    } catch (error) {
      const msg = error.response?.data?.detail || "Error al registrar vehiculo";
      alert(msg);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="formulario">
      <input name="placa" placeholder="Placa (Ej: ABC-123)" value={formData.placa} onChange={handleChange} required />
      <input name="marca" placeholder="Marca" value={formData.marca} onChange={handleChange} required />
      <input name="modelo" placeholder="Modelo" value={formData.modelo} onChange={handleChange} required />
      <input name="cliente_id" placeholder="ID del Cliente" type="number" value={formData.cliente_id} onChange={handleChange} required />
      <button type="submit">Registrar Vehiculo</button>
    </form>
  );
}

export default VehiculoForm;
