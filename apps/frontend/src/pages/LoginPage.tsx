import {FormEvent,useState} from "react";
import {api} from "../services/api";
export function LoginPage({onLogin}:{onLogin:()=>void}){
 const [username,setUsername]=useState("admin"),[password,setPassword]=useState("admin123"),[error,setError]=useState("");
 async function submit(e:FormEvent){e.preventDefault();setError("");try{const {data}=await api.post("/auth/login",{username,password});sessionStorage.setItem("access_token",data.access_token);sessionStorage.setItem("profile",JSON.stringify(data));onLogin()}catch(err:any){setError(err.response?.data?.detail||"Backend bilan aloqa yo‘q")}}
 return <div className="login-page"><form className="login-card" onSubmit={submit}><div className="login-logo">AKM</div><h1>AKM Enterprise</h1><p>Farg‘ona viloyati AKMlari boshqaruv platformasi</p><label>Login<input value={username} onChange={e=>setUsername(e.target.value)}/></label><label>Parol<input type="password" value={password} onChange={e=>setPassword(e.target.value)}/></label><button>Kirish</button>{error&&<div className="error">{error}</div>}</form></div>
}
