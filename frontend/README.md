# Apex Investment Hub

Create ApexLedger - an Investment Decision System application. 

Centralize every backend call in one services layer, and create a mock
implementation of it so the whole app runs without a real backend.

Add tests.

This project was built with [Lovable](https://lovable.dev).

## Build with Lovable

Continue developing this project in the [Lovable editor](https://lovable.dev/projects/9c8caffc-ea7c-43fc-ac75-99820bd46094).

- **Ship faster**: describe what you want to build and Lovable handles the code.
- **Stay in sync**: every change made in Lovable is committed straight to this repository.
- **Full ownership**: this code is yours. Push to `main` on GitHub and your changes sync back into Lovable, ready for your next prompt.

## Development

Prefer working locally? This project uses [Bun](https://bun.sh) for faster package management and runtime.

### Install Bun

```sh
curl -fsSL https://bun.sh/install | bash
# or on macOS: brew install oven-sh/bun/bun
```

### Run the project

```sh
git clone <this-repository-url>
cd <repository-name>
bun install
bun run dev
```

### Available Commands

```sh
bun run dev          # Start development server
bun run build        # Build for production
bun run preview      # Preview production build
bun run lint         # Run ESLint
bun run format       # Format code with Prettier
bun run test         # Run tests
bun run test:watch   # Run tests in watch mode
```
