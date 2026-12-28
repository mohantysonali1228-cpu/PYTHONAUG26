
import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import bg from "../assets/image.png";

export default function Profile() {
  const navigate = useNavigate();

  const [profile, setProfile] = useState(null);
  const [loading, setLoading] = useState(true);
  const [message, setMessage] = useState("");

  // FETCH PROFILE API
  useEffect(() => {
    const fetchProfile = async () => {
      const token = localStorage.getItem("token");

      if (!token) {
        navigate("/login", { replace: true });
        return;
      }

      try {
        const response = await fetch(
          "http://127.0.0.1:8000/api/profile/",
          {
            method: "GET",
            headers: {
              Authorization: `Token ${token}`,
              "Content-Type": "application/json",
            },
          }
        );

        const data = await response.json();

        console.log("Profile response:", data);

        if (!response.ok) {
          localStorage.removeItem("token");
          navigate("/login", { replace: true });
          return;
        }

        setProfile(data);
      } catch (error) {
        console.error("Profile error:", error);
        setMessage("Server not reachable");
      } finally {
        setLoading(false);
      }
    };

    fetchProfile();
  }, [navigate]);


  // LOGOUT API
  const handleLogout = async () => {
    const token = localStorage.getItem("token");

    try {
      const response = await fetch(
        "http://127.0.0.1:8000/api/logout/",
        {
          method: "POST",
          headers: {
            Authorization: `Token ${token}`,
            "Content-Type": "application/json",
          },
        }
      );

      const data = await response.json();

      console.log("Logout response:", data);

      if (!response.ok) {
        setMessage(data.message || "Logout failed");
        return;
      }

      localStorage.removeItem("token");
      navigate("/login", { replace: true });

    } catch (error) {
      console.error("Logout error:", error);
      setMessage("Server not reachable");
    }
  };


  // LOADING
  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <p className="text-xl font-semibold">
          Loading profile...
        </p>
      </div>
    );
  }


  // PROFILE ERROR
  if (!profile) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <p className="text-red-600">
          {message || "Profile not found"}
        </p>
      </div>
    );
  }


  // DISPLAY VALUE
  const showValue = (value) => {
    return value ? value : "Not Updated";
  };


  // PROFILE UI
  return (
    <div
      className="min-h-screen w-full flex items-center justify-center
      bg-cover bg-center bg-no-repeat px-4 py-6"
      style={{ backgroundImage: `url(${bg})` }}
    >

      <div className="w-full max-w-3xl rounded-2xl
      bg-[#FFF2E8] p-6 md:p-8 shadow-2xl">

        {/* HEADER */}
        <div className="mb-6 flex items-center justify-between">

          <div>
            <h1 className="text-3xl font-bold text-[#3B2A14]">
              My Profile
            </h1>

            <p className="mt-1 text-sm text-gray-600">
              View your personal information
            </p>
          </div>

          <div className="rounded-full bg-white p-3">
            <span className="text-3xl">👤</span>
          </div>

        </div>


        {/* USER DETAILS - TWO COLUMN */}
        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">

          {/* USERNAME */}
          <div>
            <label className="mb-1 block text-sm font-semibold text-[#3B2A14]">
              Username
            </label>

            <div className="min-h-[44px] rounded-xl bg-white
            px-4 py-3 text-sm text-gray-700 shadow-sm break-words">
              {showValue(profile.username)}
            </div>
          </div>


          {/* EMAIL */}
          <div>
            <label className="mb-1 block text-sm font-semibold text-[#3B2A14]">
              Email
            </label>

            <div className="min-h-[44px] rounded-xl bg-white
            px-4 py-3 text-sm text-gray-700 shadow-sm break-words">
              {showValue(profile.email)}
            </div>
          </div>


          {/* GENDER */}
          <div>
            <label className="mb-1 block text-sm font-semibold text-[#3B2A14]">
              Gender
            </label>

            <div className="min-h-[44px] rounded-xl bg-white
            px-4 py-3 text-sm text-gray-700 shadow-sm capitalize">
              {showValue(profile.gender)}
            </div>
          </div>


          {/* PHONE */}
          <div>
            <label className="mb-1 block text-sm font-semibold text-[#3B2A14]">
              Phone Number
            </label>

            <div className="min-h-[44px] rounded-xl bg-white
            px-4 py-3 text-sm text-gray-700 shadow-sm">
              {showValue(profile.phone)}
            </div>
          </div>


          {/* ADDRESS */}
          <div>
            <label className="mb-1 block text-sm font-semibold text-[#3B2A14]">
              Address
            </label>

            <div className="min-h-[44px] rounded-xl bg-white
            px-4 py-3 text-sm text-gray-700 shadow-sm break-words">
              {showValue(profile.address)}
            </div>
          </div>


          {/* CITY */}
          <div>
            <label className="mb-1 block text-sm font-semibold text-[#3B2A14]">
              City
            </label>

            <div className="min-h-[44px] rounded-xl bg-white
            px-4 py-3 text-sm text-gray-700 shadow-sm">
              {showValue(profile.city)}
            </div>
          </div>


          {/* DISTRICT */}
          <div>
            <label className="mb-1 block text-sm font-semibold text-[#3B2A14]">
              District
            </label>

            <div className="min-h-[44px] rounded-xl bg-white
            px-4 py-3 text-sm text-gray-700 shadow-sm">
              {showValue(profile.district)}
            </div>
          </div>


          {/* STATE */}
          <div>
            <label className="mb-1 block text-sm font-semibold text-[#3B2A14]">
              State
            </label>

            <div className="min-h-[44px] rounded-xl bg-white
            px-4 py-3 text-sm text-gray-700 shadow-sm">
              {showValue(profile.state)}
            </div>
          </div>


          {/* COUNTRY */}
          <div>
            <label className="mb-1 block text-sm font-semibold text-[#3B2A14]">
              Country
            </label>

            <div className="min-h-[44px] rounded-xl bg-white
            px-4 py-3 text-sm text-gray-700 shadow-sm">
              {showValue(profile.country)}
            </div>
          </div>

        </div>


        {/* ERROR MESSAGE */}
        {message && (
          <p className="mt-4 text-center text-sm text-red-600">
            {message}
          </p>
        )}


        {/* BUTTONS */}
        <div className="mt-6 grid grid-cols-1 gap-3 sm:grid-cols-2">

          <button
            onClick={() => navigate("/edit-profile")}
            className="rounded-xl bg-[#55A51C] py-3
            font-semibold text-white transition
            hover:bg-[#438416]"
          >
            Edit Profile
          </button>


          <button
            onClick={handleLogout}
            className="rounded-xl bg-red-500 py-3
            font-semibold text-white transition
            hover:bg-red-600"
          >
            Logout
          </button>

        </div>

      </div>
    </div>
  );
}
