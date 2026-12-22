// cc-brand — Supabase Edge Function entry point ("Build it for me" in app/builder.html). Logic: handler.ts.
import { handler } from "./handler.ts";

Deno.serve(handler);
