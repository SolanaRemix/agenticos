from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent

SCAFFOLD_ITEMS = {
    ROOT / "frontend" / "package.json": json.dumps(
        {
            "name": "agenticos-frontend",
            "private": True,
            "version": "0.1.0",
            "scripts": {
                "dev": "next dev",
                "build": "next build",
                "start": "next start",
                "lint": "next lint"
            },
            "dependencies": {
                "next": "14.2.5",
                "react": "18.3.1",
                "react-dom": "18.3.1"
            },
            "devDependencies": {
                "typescript": "^5.6.2",
                "@types/react": "^18.3.4",
                "@types/node": "^20.9.2"
            }
        },
        indent=2,
    ) + "\n",
    ROOT / "frontend" / "next.config.js": "const nextConfig = { reactStrictMode: true };\n\nmodule.exports = nextConfig;\n",
    ROOT / "frontend" / "tsconfig.json": json.dumps(
        {
            "compilerOptions": {
                "target": "ES2020",
                "lib": ["dom", "dom.iterable", "esnext"],
                "allowJs": False,
                "skipLibCheck": True,
                "strict": True,
                "forceConsistentCasingInFileNames": True,
                "noEmit": True,
                "esModuleInterop": True,
                "module": "esnext",
                "moduleResolution": "node",
                "resolveJsonModule": True,
                "isolatedModules": True,
                "jsx": "preserve"
            },
            "include": ["next-env.d.ts", "**/*.ts", "**/*.tsx"],
            "exclude": ["node_modules"]
        },
        indent=2,
    ) + "\n",
    ROOT / "frontend" / "next-env.d.ts": "/// <reference types=\"next\" />\n/// <reference types=\"next/image-types/global\" />\n\n// NOTE: This file should not be edited.\n",
    ROOT / "frontend" / "app" / "layout.tsx": "import './globals.css';\nimport type { Metadata } from 'next';\n\nexport const metadata: Metadata = {\n  title: 'AgenticOS',\n  description: 'Complete Claude logic clone for production-ready AI workflows.',\n};\n\nexport default function RootLayout({ children }: { children: React.ReactNode }) {\n  return (\n    <html lang=\"en\">\n      <body>{children}</body>\n    </html>\n  );\n}\n",
    ROOT / "frontend" / "app" / "page.tsx": "export default function Home() {\n  return (\n    <main>\n      <h1>AgenticOS Production App Scaffold</h1>\n      <p>This frontend is scaffolded for the AgenticOS production deployment.</p>\n    </main>\n  );\n}\n",
    ROOT / "frontend" / "app" / "globals.css": "html, body { margin: 0; padding: 0; font-family: system-ui, sans-serif; }\nmain { padding: 2rem; }\n",
    ROOT / "frontend" / "public" / "manifest.json": json.dumps(
        {
            "name": "AgenticOS",
            "short_name": "AgenticOS",
            "start_url": "/",
            "display": "standalone",
            "background_color": "#ffffff",
            "theme_color": "#1f2937",
            "icons": [
                {
                    "src": "/icon-192.png",
                    "sizes": "192x192",
                    "type": "image/png"
                },
                {
                    "src": "/icon-512.png",
                    "sizes": "512x512",
                    "type": "image/png"
                }
            ]
        },
        indent=2,
    ) + "\n",
    ROOT / "backend" / "package.json": json.dumps(
        {
            "name": "agenticos-backend",
            "private": True,
            "version": "0.1.0",
            "scripts": {
                "dev": "node index.js",
                "start": "node index.js"
            },
            "dependencies": {
                "express": "^4.18.4"
            }
        },
        indent=2,
    ) + "\n",
    ROOT / "backend" / "index.js": "const express = require('express');\nconst app = express();\nconst port = process.env.PORT || 3000;\n\napp.get('/', (req, res) => {\n  res.json({ message: 'AgenticOS backend scaffold is running.' });\n});\n\napp.listen(port, () => {\n  console.log(`AgenticOS backend listening on port ${port}`);\n});\n",
    ROOT / "backend" / "Dockerfile": "FROM node:20-alpine\nWORKDIR /usr/src/app\nCOPY package*.json ./\nRUN npm install --production\nCOPY . .\nEXPOSE 3000\nCMD [\"node\", \"index.js\"]\n",
    ROOT / "infra" / "k8s-deployment.yaml": "apiVersion: apps/v1\nkind: Deployment\nmetadata:\n  name: agenticos-backend\nspec:\n  replicas: 2\n  selector:\n    matchLabels:\n      app: agenticos-backend\n  template:\n    metadata:\n      labels:\n        app: agenticos-backend\n    spec:\n      containers:\n        - name: backend\n          image: agenticos/backend:latest\n          ports:\n            - containerPort: 3000\n          resources:\n            limits:\n              cpu: \"1\"\n              memory: \"1Gi\"\n",
    ROOT / "infra" / "k8s-service.yaml": "apiVersion: v1\nkind: Service\nmetadata:\n  name: agenticos-backend\nspec:\n  selector:\n    app: agenticos-backend\n  ports:\n    - protocol: TCP\n      port: 80\n      targetPort: 3000\n  type: LoadBalancer\n",
    ROOT / "PRODUCTION_APP_README.md": "# AgenticOS Production App Scaffold\n\nThis repository includes a scaffolded production app for AgenticOS.\n\n## Structure\n\n- `frontend/`: Next.js PWA frontend scaffold\n- `backend/`: Express.js backend scaffold\n- `infra/`: Kubernetes deployment and service manifests\n\n## Local development\n\n1. Frontend:\n   - `cd frontend`\n   - `npm install`\n   - `npm run dev`\n\n2. Backend:\n   - `cd backend`\n   - `npm install`\n   - `npm run dev`\n\n## Notes\n\nThis scaffold is generated automatically by `scripts/scaffold_production_app.py`. Update the generated app files to match the full AgenticOS production requirements.\n"
}


def write_item(path: Path, content: str) -> None:
    if path.exists():
        print(f"Skipped existing file: {path.relative_to(ROOT)}")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    print(f"Created file: {path.relative_to(ROOT)}")


def main() -> None:
    print("Scaffolding production app artifacts...")
    for path, content in SCAFFOLD_ITEMS.items():
        write_item(path, content)
    print("Production app scaffold complete.")
    print("Review frontend/, backend/, infra/, and PRODUCTION_APP_README.md for deployment details.")


if __name__ == "__main__":
    main()
