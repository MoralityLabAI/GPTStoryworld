import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import vm from 'node:vm';

const here = new URL('.', import.meta.url);
const reader = readFileSync(new URL('vendor/storyworld_reader.html', here), 'utf8');
const start = reader.indexOf('class StoryworldEngine {');
const end = reader.indexOf('// ========== UI CONTROLLER', start);
assert.ok(start > 0 && end > start, 'Pinned native reader extraction markers must remain present');
const context = vm.createContext({});
vm.runInContext(reader.slice(start, end) + '\nglobalThis.NativeEngine = StoryworldEngine;', context);
const worlds = JSON.parse(readFileSync(new URL('native/replay_worlds.json', here), 'utf8'));
const audit = JSON.parse(readFileSync(new URL('audit.json', here), 'utf8'));

test('native reader agrees with all 304 finite Python executions', () => {
  for (const replay of audit.cases) {
    const engine = new context.NativeEngine().load(worlds[replay.world]);
    for (const step of replay.history) {
      assert.equal(engine.state.currentEncounterId, step.scene);
      const choices = engine.getVisibleOptions(engine.getCurrentEncounter());
      assert.ok(choices.length >= 1 && choices.length <= 3);
      assert.ok(choices.some(option => option.id === step.action), 'All entered actions remain visible');
      assert.ok(engine.selectOption(step.action));
      engine.continueToNext();
    }
    assert.equal(engine.state.currentEncounterId, replay.ending);
    assert.ok(Math.abs(engine.getBNumber('char_examiner', ['Score']) * 6 - replay.reward) < 1e-10);
    assert.equal(engine.getVisibleOptions(engine.getCurrentEncounter()).length, 0);
  }
});

test('clarity variants and assisted variant reach the exemplar secret ending', () => {
  for (const variant of [...audit.information_matched_variants, 'assisted']) {
    const world = JSON.parse(readFileSync(new URL('native/relay_audit_' + variant + '.json', here), 'utf8'));
    const engine = new context.NativeEngine().load(world);
    for (const action of ['opt_inspect', 'opt_enter_code', 'opt_A1', 'opt_B0', 'opt_C0', 'opt_verify']) {
      assert.ok(engine.selectOption(action));
      engine.continueToNext();
    }
    assert.equal(engine.state.currentEncounterId, 'page_end_secret');
    assert.ok(Math.abs(engine.getBNumber('char_examiner', ['Score']) * 6 - 5) < 1e-10);
  }
});

test('hidden complements share the entire initial visible scene and menu', () => {
  for (const pair of audit.initial_alias_pairs) {
    const names = [pair.truth, pair.alternative].map(bits => bits.join('') + '_permit');
    const views = names.map(name => {
      const engine = new context.NativeEngine().load(worlds[name]);
      const page = engine.getCurrentEncounter();
      return JSON.stringify({
        text: engine.getText(page.text_script),
        options: engine.getVisibleOptions(page).map(o => ({id:o.id, text:engine.getText(o.text_script)}))
      });
    });
    assert.equal(views[0], views[1]);
  }
});

