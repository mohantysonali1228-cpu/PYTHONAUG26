import React from 'react';
import { Outlet, Link, useNavigate } from 'react-router-dom';

const AdminLayout = () => {

  const navigate = useNavigate();

  const links = [
    { name: "Dashboard", path: "/dashboard" },
    { name: "Users", path: "/users" }
  ];

  const handleLogout = () => {
    localStorage.removeItem("token");
    navigate("/login");
  };

  return (
    <div className="flex min-h-screen">

      <div className="border w-[20%] p-5 flex flex-col gap-4">

        <h1 className="text-2xl font-bold">
          Admin Panel
        </h1>

        {links.map((ele, index) => (
          <Link
            key={index}
            to={ele.path}
            className="bg-green-600 text-white p-3 rounded"
          >
            {ele.name}
          </Link>
        ))}

        <button
          onClick={handleLogout}
          className="bg-red-600 text-white p-3 rounded"
        >
          Logout
        </button>

      </div>

      <div className="w-[80%] p-5">
        <Outlet />
      </div>

    </div>
  );
};

export default AdminLayout;