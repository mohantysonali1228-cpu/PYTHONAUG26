
import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { Eye, EyeOff } from "lucide-react";
import bg from "../assets/image.png";

const input =
  "mb-4 mt-2 h-[46px] w-full rounded-xl bg-white px-4 text-sm outline-none focus:ring-2 focus:ring-[#55A51C]";

export default function Register({ onSwitch }) {
  const navigate = useNavigate();

  const [form, setForm] = useState({
    name: "",
    email: "",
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
    setLoading(true);

    try {
      const response = await fetch(
        "http://127.0.0.1:8000/api/register/",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            username: form.name.trim().replace(/\s+/g, " "),
            email: form.email.trim(),
            password: form.password,
          }),
        }
      );

      const data = await response.json().catch(() => ({}));

      console.log("FULL BACKEND RESPONSE:", data);

      if (!response.ok || !data.status) {
        let errorMessage = "Registration failed.";

        if (data.errors || data.message) {
          const errors = data.errors || data.message;

          if (
            typeof errors === "object" &&
            !Array.isArray(errors)
          ) {
            errorMessage = Object.entries(errors)
              .map(([field, messages]) => {
                const message = Array.isArray(messages)
                  ? messages.join(", ")
                  : String(messages);

                return `${field}: ${message}`;
              })
              .join("\n");
          } else {
            errorMessage = String(errors);
          }
        } else if (data.detail) {
          errorMessage = data.detail;
        }

        setError(errorMessage);
        return;
      }

      // Registration successful
      alert(
        `Account created successfully! Welcome ${
          data.username || form.name
        }! Please login now.`
      );

      setForm({
        name: "",
        email: "",
        password: "",
      });

      setShowPassword(false);

      // Go to Login Page
      navigate("/login");

    } catch (err) {
      console.error("Registration error:", err);

      setError(
        "Server not reachable. Please start your Django server."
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

          <h1 className="mt-10 text-[56px] font-extrabold leading-[60px]">
            Every big thing
            <br />
            starts small
          </h1>

          <p className="mt-6 text-xl">
            Sign up and start growing.
          </p>
        </div>

        {/* Register Form */}

        <form
          onSubmit={submit}
          className="w-[446px] shrink-0 rounded-[28px] bg-[#FFF2E8] px-6 py-12 text-[#3B2A14] shadow-2xl sm:px-12"
        >
          <h2 className="mb-10 text-center text-3xl font-semibold">
            Create your account
          </h2>

          {/* Full Name */}

          <label className="text-xs font-semibold">
            Full name

            <input
              className={input}
              type="text"
              name="name"
              placeholder="Enter your full name"
              value={form.name}
              onChange={change}
              autoComplete="name"
              required
            />
          </label>

          {/* Email */}

          <label className="text-xs font-semibold">
            Email address

            <input
              className={input}
              type="email"
              name="email"
              placeholder="Enter your email"
              value={form.email}
              onChange={change}
              autoComplete="email"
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
                placeholder="At least 8 characters"
                minLength={8}
                value={form.password}
                onChange={change}
                autoComplete="new-password"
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

          {/* Error Message */}

          {error && (
            <p className="mb-3 whitespace-pre-line text-sm text-red-600">
              {error}
            </p>
          )}

          {/* Submit Button */}

          <button
            type="submit"
            disabled={loading}
            className="mt-6 h-[47px] w-full rounded-xl bg-[#55A51C] font-semibold text-white transition hover:bg-[#438716] disabled:cursor-not-allowed disabled:opacity-60"
          >
            {loading ? "Creating account..." : "Sign up"}
          </button>

          {/* Login Link */}

          <p className="mt-6 text-center text-xs">
            Already have an account?{" "}
            <button
              type="button"
              onClick={onSwitch}
              className="font-bold text-[#55A51C]"
            >
              Log in
            </button>
          </p>
        </form>
      </main>
    </div>
  );
}
