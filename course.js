// The shape of the course, used by the room's door, the notebook and the lesson pages.
window.COURSE = {
  live: 12, // the last lesson people can open. Later ones are in the app but closed, and tools/build.py leaves their recordings and pictures off phones
  name: 'Course 1', trip: 'A trip to China',
  chapters: [
    { name: 'First evening', titles: ['Meeting someone', 'Where are you from?', 'Sorry, say that again?', 'The taxi', 'The hotel desk', 'The wrong room'] },
    { name: 'Eating and paying', titles: ['How many, how much?', 'Ordering tea', 'The noodle shop', 'Breakfast', 'Too expensive', 'Dinner'] },
    { name: 'Getting around', titles: ['Where is it?', 'Directions', 'The train station', 'Telling the time', 'Making plans', 'Lost'] },
    { name: 'People', titles: ['Li Ming’s friends', 'Family', 'Work', 'What you like', 'Feeling ill', 'The last night'] }
  ],
  // what a finished lesson brings back. All of it ends up in the notebook; see rewards.js and papers.js
  gifts: { '01': 'a luggage tag', '02': 'a postcard', '03': 'a folded map', '04': 'a taxi receipt', '05': 'a key card', '06': 'a note from Wang Lan', '07': 'a fruit bag', '08': 'a tea bill', '09': 'an order slip', '10': 'a napkin', '11': 'a price tag', '12': 'the dinner bill', '13': 'a shopping list', '14': 'a map he drew', '15': 'a train ticket', '16': 'a punched ticket', '17': 'a phone pad', '18': 'a wet street map', '19': 'a photo', '20': 'a drawing', '21': 'a crumpled bill', '22': 'a cinema ticket', '23': 'a note', '24': 'your boarding pass' }
};
COURSE.titles = COURSE.chapters.flatMap(c => c.titles);
COURSE.id = n => String(n + 1).padStart(2, '0');
// names with a recorded version: file, characters, pinyin
window.NAMES = { jake: ['n-jake', '杰克', 'Jiékè'], jack: ['n-jake', '杰克', 'Jiékè'], mark: ['n-mark', '马克', 'Mǎkè'], anna: ['n-anna', '安娜', 'Ānnà'], tom: ['n-tom', '汤姆', 'Tāngmǔ'], emma: ['n-emma', '艾玛', 'Àimǎ'], lisa: ['n-lisa', '丽莎', 'Lìshā'] };
// Tells you when a newer version has been saved, instead of making you close and reopen the app
window.FRESH = () => { const sw = navigator.serviceWorker; if (!sw) return; const had = !!sw.controller; let said = 0;
  sw.register('sw.js', { updateViaCache: 'none' }).then(r => document.addEventListener('visibilitychange', () => { if (!document.hidden) r.update().catch(() => {}); })).catch(() => {});
  sw.addEventListener('controllerchange', () => { if (!had || said++) return; const b = document.createElement('button'); b.id = 'fresh'; b.textContent = 'There’s a new version. Load it'; b.style.cssText = 'position:fixed;z-index:30;left:50%;transform:translateX(-50%);top:calc(66px + env(safe-area-inset-top,0px));min-height:48px;padding:0 22px;border:0;border-radius:24px;background:#ffd0a0;color:#231a1c;font:17px Outfit,system-ui,sans-serif;white-space:nowrap;box-shadow:0 8px 24px rgba(0,0,0,.4);cursor:pointer'; b.onclick = () => location.reload(); document.body.append(b); }); };
