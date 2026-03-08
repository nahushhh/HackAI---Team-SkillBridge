const fs = require('fs');
const jsdom = require('jsdom');
const { JSDOM, VirtualConsole } = jsdom;

const html = fs.readFileSync('frontend/index.html', 'utf8');
const js = fs.readFileSync('frontend/frontend.js', 'utf8');

const modifiedHtml = html.replace('<script src="frontend.js"></script>', `<script>${js}</script>`);

const virtualConsole = new VirtualConsole();
virtualConsole.on("jsdomError", (e) => {
    console.error("JSDOM Error:", e.message, e.detail);
});
virtualConsole.on("error", (e) => {
    console.error("DOM Error:", e);
});

const dom = new JSDOM(modifiedHtml, {
    runScripts: "dangerously",
    virtualConsole,
    beforeParse(window) {
        window.localStorage = { getItem: () => null, setItem: () => { }, removeItem: () => { } };
        window.matchMedia = () => ({ matches: false });
        window.IntersectionObserver = class { observe() { } };
        window.alert = () => { };
    }
});

console.log("Script execution finished.");
