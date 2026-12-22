// Local only: npx deno run -A dev.ts → http://localhost:8790 (not deployed: nothing imports it)
import { handler } from "./handler.ts";
Deno.serve({ port: 8790 }, handler);
