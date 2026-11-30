// Nội dung hiện hành được biên tập trong snapshot Revised; không trộn kho phase2 cũ.
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {buildStatic} from './build-static.mjs';
export const project=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
export const build=buildStatic;
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url))build();
