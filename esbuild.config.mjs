import * as esbuild from 'esbuild';
import esbuildPluginTsc from 'esbuild-plugin-tsc'; // Plugin para TypeScript
import glob from 'fast-glob';

const entryPoints = await glob(['/home/server_web/www/Intranet/frontend/**/*.{ts,js}'])

let ctx = await esbuild.context({
    absWorkingDir: '/home/server_web/www/Intranet/frontend/ts',
    outdir: '/home/server_web/www/Intranet/major/static/js/components',
    entryPoints: entryPoints,
    platform: 'browser', // Para navegadores
    minify: true, // Minimiza el códigoF
    bundle: true, // Empaqueta dependencias
    write: true, // Escribe los archivos
    plugins: [
        esbuildPluginTsc({ tsconfig: '/home/server_web/www/Intranet/tsconfig.json' })
    ],
    loader: { '.ts': 'ts' } // Carga archivos TypeScript
});

await ctx.watch();
console.log('Watching...');