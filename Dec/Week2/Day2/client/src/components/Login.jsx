
import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { Eye, EyeOff } from "lucide-react";
import bg from "../assets/image.png";

const input =
  "mb-4 mt-2 h-[46px] w-full rounded-xl bg-white px-4 text-sm outline-none focus:ring-2 focus:ring-[#55A51C]";

export default function Login({ onSwitch }) {
  const navigate = useNavigate();

  const [form, setForm] = useState({
    username: "",
    password: "",
  });

  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const [showPassword, setShowPassword] = useState(false);

  const change = (e) => {
    setForm({
      ...form,
      [e.target.name]: e.target.value,
    });
  };

  const submit = async (e) => {
    e.preventDefault();
    setError("");

    // Form validation
    if (!form.username.trim() || !form.password) {
      setError("Please enter username and password.");
      return;
    }

    setLoading(true);

    try {
      const res = await fetch(
        "http://127.0.0.1:8000/api/login/",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            username: form.username.trim(),
            password: form.password,
          }),
        }
      );

      const data = await res.json().catch(() => ({}));

      console.log("Login response:", data);

      if (!res.ok || !data.status) {
        setError(
          data.message || "Invalid username or password."
        );
        return;
      }

      // Store Authentication Token
      if (!data.token) {
        setError("Authentication token not received.");
        return;
      }

      localStorage.setItem("token", data.token);

      const username =
        data.username ||
        data.user?.username ||
        form.username;

      alert(`Welcome ${username}!`);

      setForm({
        username: "",
        password: "",
      });

      setShowPassword(false);

      // Redirect to Profile Page
      navigate("/profile", { replace: true });

    } catch (err) {
      console.error("Login error:", err);

      setError(
        "Server not reachable. Please start Django server."
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div
      className="min-h-screen w-full bg-cover bg-center bg-no-repeat"
      style={{ backgroundImage: `url(${bg})` }}
    >
      <main className="mx-auto flex min-h-screen w-full max-w-[1400px] flex-row items-start justify-between gap-8 px-[5%] py-[50px]">

        {/* Left Section */}

        <div className="shrink-0 self-start text-[#FFF2E8]">
          <h2 className="font-serif text-3xl font-bold">
            Sprout
          </h2>

          <h1 className="mt-24 text-[56px] font-extrabold leading-[60px]">
            Every big thing
            <br />
            starts small
          </h1>

          <p className="mt-6 text-xl">
            Log in and continue growing.
          </p>
        </div>

        {/* Login Form */}

        <form
          onSubmit={submit}
          className="w-[446px] shrink-0 rounded-[28px] bg-[#FFF2E8] px-12 py-12 text-[#3B2A14] shadow-2xl"
        >
          <h2 className="mb-10 text-center text-3xl font-semibold">
            Log in to your account
          </h2>

          {/* Username */}

          <label className="text-xs font-semibold">
            Username

            <input
              className={input}
              type="text"
              name="username"
              placeholder="Enter your username"
              value={form.username}
              onChange={change}
              autoComplete="username"
              required
            />
          </label>

          {/* Password */}

          <label className="text-xs font-semibold">
            Password

            <div className="relative mb-4 mt-2">
              <input
                className="h-[46px] w-full rounded-xl bg-white px-4 pr-12 text-sm outline-none focus:ring-2 focus:ring-[#55A51C]"
                type={showPassword ? "text" : "password"}
                name="password"
                placeholder="Enter your password"
                value={form.password}
                onChange={change}
                autoComplete="current-password"
                required
              />

              <button
                type="button"
                onClick={() => setShowPassword(!showPassword)}
                className="absolute right-4 top-1/2 -translate-y-1/2 text-gray-500 transition hover:text-[#55A51C]"
                aria-label={
                  showPassword ? "Hide password" : "Show password"
                }
              >
                {showPassword ? (
                  <EyeOff size={20} />
                ) : (
                  <Eye size={20} />
                )}
              </button>
            </div>
          </label>

          {/* Error */}

          {error && (
            <p className="mb-3 whitespace-pre-line text-sm text-red-600">
              {error}
            </p>
          )}

          {/* Login Button */}

          <button
            type="submit"
            disabled={loading}
            className="mt-6 h-[47px] w-full rounded-xl bg-[#55A51C] font-semibold text-white transition hover:bg-[#438716] disabled:cursor-not-allowed disabled:opacity-60"
          >
            {loading ? "Logging in..." : "Log in"}
          </button>

          {/* Register Link */}

          <p className="mt-6 text-center text-xs">
            Don't have an account?{" "}
            <button
              type="button"
              onClick={onSwitch}
              className="font-bold text-[#55A51C]"
            >
              Sign up
            </button>
          </p>
        </form>
      </main>
    </div>
  );
}
