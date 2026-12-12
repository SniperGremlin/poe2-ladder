const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const config = JSON.parse(fs.readFileSync('game_config.json', 'utf8'));
for (const path of ['index.html', 'static/index.html', 'static/survey.html', 'static/results.html']) {
  const html = fs.readFileSync(path, 'utf8');
  for (const match of html.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)) new vm.Script(match[1], {filename: path});
  const constants = {};
  for (const name of ['BASE_CLASSES','CLASS_BASE','ASCENDANCIES','LEAGUES','LEAGUE_TABS']) {
    const match = html.match(new RegExp(`const ${name} = ([\\s\\S]*?);`));
    if (match) constants[name] = vm.runInNewContext('(' + match[1] + ')');
  }
  if (constants.BASE_CLASSES) {
    for (const [base, list] of Object.entries(config.classes)) {
      for (const cls of [base, ...list]) {
        assert(constants.BASE_CLASSES[base].includes(cls), `${path}: missing ${cls}`);
        assert.equal(constants.CLASS_BASE[cls], base);
      }
    }
  }
  if (constants.ASCENDANCIES) {
    assert.equal(JSON.stringify(Object.fromEntries(constants.ASCENDANCIES.map(x => [x.base, x.list]))), JSON.stringify(config.classes));
    assert.equal(JSON.stringify(constants.LEAGUES.map(x => x.id)), JSON.stringify(config.seasonal_leagues));
  }
  if (constants.LEAGUE_TABS) assert.equal(JSON.stringify(constants.LEAGUE_TABS.slice(1)), JSON.stringify(config.seasonal_leagues));
  console.log('PASS', path);
}
