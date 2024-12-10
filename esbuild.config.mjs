import * as esbuild from 'esbuild';
import esbuildPluginTsc from 'esbuild-plugin-tsc'; // Plugin para TypeScript
import glob from 'fast-glob';

const entryPoints = await glob(['C:/Users/soporte06/Documents/Projects/intranet/frontend/**/*.{ts,js}'])

let ctx = await esbuild.context({
    absWorkingDir: 'C:\\Users\\soporte06\\Documents\\Projects\\Intranet\\frontend\\ts',
    outdir: 'C:\\Users\\soporte06\\Documents\\Projects\\Intranet\\major\\static\\js\\components',
    entryPoints: entryPoints,
    platform: 'browser', // Para navegadores
    minify: true, // Minimiza el códigoF
    bundle: true, // Empaqueta dependencias
    write: true, // Escribe los archivos
    plugins: [
        esbuildPluginTsc({ tsconfig: 'C:\\Users\\soporte06\\Documents\\Projects\\Intranet\\tsconfig.json' })
    ],
    loader: { '.ts': 'ts' } // Carga archivos TypeScript
});

await ctx.watch();
console.log('Watching...');