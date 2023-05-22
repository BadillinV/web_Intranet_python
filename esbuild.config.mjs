import * as esbuild from 'esbuild';

let ctx = await esbuild.context({
    absWorkingDir: 'C:\\Users\\soporte06\\Desktop\\Proyectos Web Django\\intranet\\frontend\\js',
    entryPoints: ['app.js', 'viewPasswd.js', 'dropdown.js', 'menuContext.js', 'capturedBlocked.js',
                    'viewer.js', 'calendar.js', 'search.js', 'carousel.js', 'notyf.js'],
    outdir: 'C:\\Users\\soporte06\\Desktop\\Proyectos Web Django\\intranet\\major\\static\\js',
    platform: 'browser',
    minify: true,
    bundle: true,
    write: true
});

await ctx.watch();
console.log('Watching...');