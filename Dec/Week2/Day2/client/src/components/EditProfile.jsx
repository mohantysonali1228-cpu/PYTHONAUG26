
import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import bg from "../assets/image.png";

export default function EditProfile() {
  const navigate = useNavigate();

  const [form, setForm] = useState({
    gender: "",
    phone: "",
    address: "",
    city: "",
    district: "",
    state: "",
    country: "",
  });

  const [userId, setUserId] = useState(null);
  const [loading, setLoading] = useState(true);
  const [updating, setUpdating] = useState(false);
  const [message, setMessage] = useState("");
  const [messageType, setMessageType] = useState("");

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

        if (!response.ok) {
          localStorage.removeItem("token");
          navigate("/login", { replace: true });
          return;
        }

        setUserId(data.user_id);

        setForm({
          gender: data.gender || "",
          phone: data.phone || "",
          address: data.address || "",
          city: data.city || "",
          district: data.district || "",
          state: data.state || "",
          country: data.country || "",
        });

      } catch (error) {
        console.error("Fetch profile error:", error);
        setMessage("Server not reachable");
        setMessageType("error");

      } finally {
        setLoading(false);
      }
    };

    fetchProfile();
  }, [navigate]);


  // HANDLE INPUT CHANGE
  const handleChange = (e) => {
    const { name, value } = e.target;

    setForm((prev) => ({
      ...prev,
      [name]: value,
    }));
  };


  // UPDATE PROFILE API
  const handleSubmit = async (e) => {
    e.preventDefault();

    const token = localStorage.getItem("token");

    if (!userId) {
      setMessage("User ID not found. Please refresh.");
      setMessageType("error");
      return;
    }

    if (
      form.phone &&
      !/^[0-9]{10,15}$/.test(form.phone.trim())
    ) {
      setMessage("Please enter a valid phone number");
      setMessageType("error");
      return;
    }

    setUpdating(true);
    setMessage("");

    try {
      const response = await fetch(
        `http://127.0.0.1:8000/api/user-profile/${userId}/`,
        {
          method: "PUT",
          headers: {
            "Content-Type": "application/json",
            Authorization: `Token ${token}`,
          },
          body: JSON.stringify({
            gender: form.gender,
            phone: form.phone.trim(),
            address: form.address.trim(),
            city: form.city.trim(),
            district: form.district.trim(),
            state: form.state.trim(),
            country: form.country.trim(),
          }),
        }
      );

      const data = await response.json();

      console.log("Update response:", data);

      if (!response.ok) {
        setMessage(data.message || "Profile update failed");
        setMessageType("error");
        return;
      }

      setMessage(
        data.message || "Profile updated successfully!"
      );
      setMessageType("success");

      setTimeout(() => {
        navigate("/profile", { replace: true });
      }, 1000);

    } catch (error) {
      console.error("Update error:", error);
      setMessage("Server not reachable");
      setMessageType("error");

    } finally {
      setUpdating(false);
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


  // INPUT STYLE
  const inputStyle =
    "mt-2 h-11 w-full rounded-xl border border-gray-200 bg-white px-4 text-sm text-gray-700 outline-none transition focus:border-[#55A51C] focus:ring-2 focus:ring-[#55A51C]/20";


  // EDIT PROFILE UI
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
              Edit Profile
            </h1>

            <p className="mt-1 text-sm text-gray-600">
              Update your personal information
            </p>
          </div>

          <div className="rounded-full bg-white p-3">
            <span className="text-3xl">✏️</span>
          </div>

        </div>


        {/* EDIT FORM */}
        <form onSubmit={handleSubmit}>

          <div className="grid grid-cols-1 gap-x-5 gap-y-4 sm:grid-cols-2">

            {/* GENDER */}
            <div>
              <label className="text-sm font-semibold text-[#3B2A14]">
                Gender
              </label>

              <select
                name="gender"
                value={form.gender}
                onChange={handleChange}
                className={inputStyle}
              >
                <option value="">Select Gender</option>
                <option value="male">Male</option>
                <option value="female">Female</option>
                <option value="other">Other</option>
              </select>
            </div>


            {/* PHONE */}
            <div>
              <label className="text-sm font-semibold text-[#3B2A14]">
                Phone Number
              </label>

              <input
                type="tel"
                name="phone"
                value={form.phone}
                onChange={handleChange}
                placeholder="Enter phone number"
                maxLength={15}
                className={inputStyle}
              />
            </div>


            {/* ADDRESS - FULL WIDTH */}
            <div className="sm:col-span-2">
              <label className="text-sm font-semibold text-[#3B2A14]">
                Address
              </label>

              <textarea
                name="address"
                value={form.address}
                onChange={handleChange}
                placeholder="Enter your address"
                rows={2}
                className="mt-2 w-full resize-none rounded-xl
                border border-gray-200 bg-white px-4 py-3
                text-sm text-gray-700 outline-none transition
                focus:border-[#55A51C] focus:ring-2
                focus:ring-[#55A51C]/20"
              />
            </div>


            {/* CITY */}
            <div>
              <label className="text-sm font-semibold text-[#3B2A14]">
                City
              </label>

              <input
                type="text"
                name="city"
                value={form.city}
                onChange={handleChange}
                placeholder="Enter city"
                className={inputStyle}
              />
            </div>


            {/* DISTRICT */}
            <div>
              <label className="text-sm font-semibold text-[#3B2A14]">
                District
              </label>

              <input
                type="text"
                name="district"
                value={form.district}
                onChange={handleChange}
                placeholder="Enter district"
                className={inputStyle}
              />
            </div>


            {/* STATE */}
            <div>
              <label className="text-sm font-semibold text-[#3B2A14]">
                State
              </label>

              <input
                type="text"
                name="state"
                value={form.state}
                onChange={handleChange}
                placeholder="Enter state"
                className={inputStyle}
              />
            </div>


            {/* COUNTRY */}
            <div>
              <label className="text-sm font-semibold text-[#3B2A14]">
                Country
              </label>

              <input
                type="text"
                name="country"
                value={form.country}
                onChange={handleChange}
                placeholder="Enter country"
                className={inputStyle}
              />
            </div>

          </div>


          {/* SUCCESS / ERROR MESSAGE */}
          {message && (
            <p
              className={`mt-4 text-center text-sm font-semibold ${
                messageType === "success"
                  ? "text-green-700"
                  : "text-red-600"
              }`}
            >
              {message}
            </p>
          )}


          {/* BUTTONS */}
          <div className="mt-6 grid grid-cols-1 gap-3 sm:grid-cols-2">

            <button
              type="submit"
              disabled={updating}
              className="rounded-xl bg-[#55A51C] py-3
              font-semibold text-white transition
              hover:bg-[#438416] disabled:opacity-60"
            >
              {updating ? "Updating..." : "Update Profile"}
            </button>


            <button
              type="button"
              onClick={() => navigate("/profile")}
              className="rounded-xl border border-[#55A51C]
              py-3 font-semibold text-[#3B2A14]
              transition hover:bg-white"
            >
              Cancel
            </button>

          </div>

        </form>

      </div>
    </div>
  );
}
