import { useState } from "react";
import axios from "axios";

function ClienteForm({ onClienteCreado }) {
  const [formData, setFormData] = useState({
    nombre: "",
    telefono: "",
    email: "",
  });

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await axios.post("http://localhost:8000/clientes/", formData);
      alert("Cliente registrado con éxito");
      setFormData({ nombre: "", telefono: "", email: "" });
      if (onClienteCreado) onClienteCreado(); // refrescar lista
    } catch (error) {
      alert("Error al registrar cliente");
    }
  };

  return (
    <form onSubmit={handleSubmit} className="formulario">
      <input
        name="nombre"
        placeholder="Nombre"
        value={formData.nombre}
        onChange={handleChange}
        required
      />
      <input
        name="telefono"
        placeholder="Teléfono"
        value={formData.telefono}
        onChange={handleChange}
      />
      <input
        name="email"
        placeholder="Email"
        value={formData.email}
        onChange={handleChange}
      />
      <button type="submit">Registrar Cliente</button>
    </form>
  );
}

export default ClienteForm;
