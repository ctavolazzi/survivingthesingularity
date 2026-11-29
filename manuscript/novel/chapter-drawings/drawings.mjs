// Chapter heading drawings for the novel, stashed for later (CT, 2026-11-29: "Draw the full set and stash them for
// later"). One for each chapter, Pondwater and the Epilogue: 42. None for a Meanwhile (CT, same day). Not in any PDF
// or page yet.
//
// Each is one unbroken pen line, the kind CT liked on the sample page of thecoffeejesus.com ("YES I like this!!!"):
// the pen goes down once and does not lift, heavier in the turns, thin on the pulls, a blot where it sets down and a
// flick where it lifts. "line" is the points the pen passes through; this file runs a soft curve through them with a
// little wobble (seeded by the name, so the same every run) and writes the ink as a filled shape.
//
//   node manuscript/novel/chapter-drawings/drawings.mjs
//
// writes svg/<name>.svg (ink in currentColor, 160 by 80) and sheet.html (all of them on one page).
// "what" says what the drawing is and where in the book it comes from. Claude chose every subject; the titles are the
// book's at edit 501. The same code draws the eight on the sample page (thecoffeejesus, scripts/build_gallery.mjs).
import { writeFileSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = dirname(fileURLToPath(import.meta.url));

/** Points around an oval, in degrees (0 is the right-hand side, 90 the bottom). */
const ring = (cx, cy, rx, ry, from, sweep, n = 8) => Array.from({ length: n + 1 }, (_, k) => {
    const a = (from + (sweep * k) / n) * Math.PI / 180;
    return [cx + rx * Math.cos(a), cy + ry * Math.sin(a)];
});
/** Corners that stay corners: a point just before and just after each one, so the curve turns tightly there
    and does not swing wide. */
const S = (...pts) => pts.flatMap((p, k) => {
    const toward = (q) => { const d = Math.hypot(q[0] - p[0], q[1] - p[1]) || 1, t = Math.min(1.6, d / 3) / d; return [p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t]; };
    const a = pts[k - 1], b = pts[k + 1];
    return [...(a ? [toward(a)] : [p]), ...(b ? [toward(b)] : [p])];
});
/** Points turned about a centre, for a tilted glass. */
const rot = (pts, cx, cy, deg) => pts.map(([x, y]) => { const a = deg * Math.PI / 180; return [cx + x * Math.cos(a) - y * Math.sin(a), cy + x * Math.sin(a) + y * Math.cos(a)]; });
const PINT = [[-6, 18], [-9, -18], [9, -18], [6, 18], [-6, 18]];
/** A five-armed star, for the starfish. */
const star = (cx, cy, out, inn, turn = -90) => Array.from({ length: 11 }, (_, k) => {
    const a = (turn + k * 36) * Math.PI / 180, r = k % 2 ? inn : out;
    return [cx + r * Math.cos(a), cy + r * Math.sin(a)];
});

export const DRAWINGS = [
    { name: 'chapter-00', title: 'Chapter 0: Three Glasses Up', what: 'Three glasses raised together ("Three glasses up, catching the neon.").',
        line: [[28, 68], [38, 64], ...S(...rot(PINT, 52, 46, 16)), [50, 60], [62, 56], ...S(...rot(PINT, 80, 38, 0)), [84, 54], [98, 58], ...S(...rot(PINT, 108, 46, -16)), [112, 62], [124, 64], [134, 60]] },
    { name: 'chapter-01', title: 'Chapter 1: A Bet for Lamb', what: 'A leg of lamb on a platter: what the five-year bet is paid in.',
        line: [[22, 60], [34, 57], ...ring(80, 58, 46, 9, 180, 360, 12), [40, 52], [50, 38], [64, 28], [82, 25], [98, 31], [105, 41], [102, 50], [108, 44], [118, 35], [121, 29],
            [126, 30], [125, 35], [130, 37], [128, 42], [122, 40], [112, 49], [100, 55], [80, 57], [60, 55], [46, 50], [40, 45]] },
    { name: 'chapter-02', title: 'Chapter 2: The Coin Slot', what: 'A coin over a slot.',
        line: [[30, 67], [42, 65], ...S([48, 65], [48, 36], [112, 36], [112, 65], [48, 65]), [58, 54], ...S([66, 45], [94, 45], [94, 48], [66, 48], [66, 45]), [74, 40], [79, 32],
            ...ring(80, 19, 11, 11, 95, 365, 10), [78, 16], [83, 15], [82, 22]] },
    { name: 'chapter-03', title: 'Chapter 3: A Satellite Over the Star Thistle', what: 'A star thistle on its stem, and a satellite above it.',
        line: [[30, 70], [48, 68], [62, 70], [64, 58], [61, 52], ...ring(64, 46, 6.5, 6, 130, 280, 6), [58, 40], [55, 29], [61, 38], [62, 26], [65, 37], [70, 27], [69, 39], [75, 31], [71, 42],
            [82, 36], [92, 26], ...S([96, 24], [96, 14], [108, 14], [108, 24], [96, 24]), [96, 19], ...S([90, 19], [78, 16], [78, 10], [90, 13]), [96, 16], [108, 18],
            ...S([114, 17], [126, 20], [126, 26], [114, 23]), [108, 21], [104, 24], [104, 31], [109, 33]] },
    { name: 'chapter-04', title: 'Chapter 4: Cell G14', what: 'A spreadsheet with one cell filled in.',
        line: [[28, 64], ...S([40, 60], [40, 20], [120, 20], [120, 60], [40, 60], [40, 47], [120, 47], [120, 33], [40, 33], [40, 20], [66, 20], [66, 60], [94, 60], [94, 20]), [94, 33],
            [69, 46], [73, 34], [78, 46], [82, 34], [87, 46], [91, 35], [96, 40]] },
    { name: 'chapter-05', title: 'Chapter 5: The Tenant Who Paid No Rent', what: 'The computer tower that ran up the $2,011.46 power bill, and its cord.',
        line: [[30, 65], [46, 63], ...S([58, 63], [58, 15], [98, 15], [98, 63], [58, 63]), [64, 56], [69, 48], ...ring(78, 45, 9, 9, 180, 380, 9), [76, 34], [75, 28], ...ring(78, 24, 3.2, 3.2, 180, 360, 6),
            [86, 30], [98, 50], [110, 55], [118, 63], [126, 58], [132, 61], [134, 56], [140, 55]] },
    { name: 'chapter-06', title: 'Chapter 6: Two Minutes and Eleven Seconds', what: 'A stopwatch.',
        line: [[62, 14], [72, 10], [88, 10], [89, 15], [84, 17], [84, 23], ...ring(80, 46, 23, 23, -80, 364, 14), [81, 31], [80, 46], [86, 40], [94, 34]] },
    { name: 'chapter-07', title: "Chapter 7: You're Early", what: '"The phone lit up on the seat." The same drawing as the sample page.',
        line: [[45, 66], [62, 62], [61, 40], [60, 20], [61, 15], [65, 13], [80, 12], [92, 12], [96, 14], [98, 19], [99, 40], [100, 58], [98, 62], [94, 64],
            [80, 65], [66, 65], [62, 62], [66, 54], [71, 46], ...ring(80, 33, 10, 7.5, 135, 335, 10), [74, 47], [82, 53], [92, 63], [104, 65], [115, 62]] },
    { name: 'chapter-08', title: 'Chapter 8: Elijah Madrona', what: 'A microphone on a stand: the stage where he is the joke of the room.',
        line: [[54, 70], [70, 68], [92, 69], [81, 68], [80, 54], [80, 40], [71, 37], [68, 28], [71, 35], [80, 39], [89, 35], [92, 28], [89, 37], [80, 40], [80, 34],
            ...ring(80, 21, 8, 12, 90, 366, 10), [73, 19], [80, 22], [87, 19]] },
    { name: 'chapter-09', title: 'Chapter 9: The Wrong Verb', what: 'A plug on its cord ("It does not leave. It stays where the power is.").',
        line: [[26, 58], [38, 66], [50, 54], [60, 48], ...S([70, 46], [70, 34], [92, 34], [92, 58], [70, 58], [70, 46]), [80, 40], ...S([92, 40], [111, 40], [111, 43], [93, 43], [93, 50], [111, 50], [111, 53], [92, 53]), [86, 56]] },
    { name: 'chapter-10', title: 'Chapter 10: Frozen Peas', what: 'A pea pod.',
        line: [[34, 54], [46, 60], [60, 64], [80, 66], [100, 62], [116, 50], [124, 38], [129, 30], [131, 25], [126, 29], [120, 35], [113, 32], [106, 36], [104, 43], [97, 39], [90, 43],
            [88, 50], [81, 46], [74, 50], [72, 56], [65, 52], [58, 56], [52, 60], [45, 58], [40, 53], [37, 46], [41, 43]] },
    { name: 'chapter-11', title: "Chapter 11: It's Always a Strap", what: 'A strap through its buckle.',
        line: [[24, 38], [50, 36], [76, 37], ...S([80, 28], [98, 28], [98, 56], [80, 56], [80, 28]), [90, 30], [100, 37], [120, 36], [134, 38], [138, 42], [134, 46], [120, 47], [100, 46],
            ...S([89, 46], [89, 36], [89, 46]), [76, 46], [50, 47], [28, 46], [23, 42], [26, 38]] },
    { name: 'chapter-12', title: 'Chapter 12: The Seventeen-Dollar Shower', what: 'A shower head and its water.',
        line: [[40, 72], [40, 46], [40, 24], [46, 15], [60, 12], [70, 16], [73, 25], ...S([62, 26], [86, 26], [88, 31], [60, 31], [62, 26]), [64, 32], [62, 44], [66, 54], [63, 67], [69, 67], [72, 54],
            [70, 44], [74, 33], [80, 33], [78, 44], [82, 54], [80, 67], [86, 60], [88, 48], [86, 38]] },
    { name: 'chapter-13', title: 'Chapter 13: The Buckets in the Barn', what: 'One of the buckets.',
        line: [[46, 70], [62, 67], [59, 50], [57, 34], ...ring(80, 33, 23, 6, 180, 360, 10), [60, 15], [80, 8], [100, 15], [103, 33], [101, 50], [98, 67], [80, 71], [62, 67]] },
    { name: 'chapter-14', title: 'Chapter 14: A Stain Shaped Like Ohio', what: 'The stain: the outline of Ohio, drawn as a water mark.',
        line: [[58, 20], [70, 23], [80, 27], [92, 21], [103, 14], [105, 30], [103, 42], [97, 52], [91, 58], [87, 66], [79, 62], [72, 68], [63, 64], [56, 62], [55, 40], [58, 20],
            [66, 28], [78, 32], [88, 30], [92, 42], [84, 52], [72, 54], [64, 46], [68, 38], [78, 40], [80, 46]] },
    { name: 'chapter-15', title: 'Chapter 15: The Twenty, Folded Small', what: 'A twenty-dollar bill with a fold down the middle.',
        line: [[30, 60], ...S([42, 56], [42, 28], [118, 28], [118, 56], [42, 56], [42, 28], [80, 28], [80, 56]), [72, 52], ...ring(61, 42, 8, 9.5, 60, 372, 9), [58, 40], [62, 38], [63, 44]] },
    { name: 'chapter-16', title: 'Chapter 16: The Red Bin', what: 'The bin, with a curl of swarf springing out of it ("Swarf goes in the red bin.").',
        line: [[34, 68], [50, 66], ...S([54, 66], [47, 38], [113, 38], [106, 66], [54, 66]), [58, 54], [64, 40], [69, 29], ...ring(76, 25, 6, 6, 180, 520, 10), ...ring(89, 18, 5, 5, 180, 520, 10),
            [97, 23], [103, 31], [100, 38]] },
    { name: 'chapter-17', title: 'Chapter 17: Twice Certified', what: 'A certificate with its seal and ribbons.',
        line: [[30, 62], ...S([40, 58], [40, 16], [120, 16], [120, 58], [40, 58]), [46, 46], [50, 26], [96, 26], [96, 34], [50, 34], [50, 42], [80, 42], [90, 44], ...ring(101, 46, 8, 8, 180, 372, 8),
            [97, 54], [93, 69], [99, 63], [104, 69], [105, 54]] },
    { name: 'chapter-18', title: 'Chapter 18: Gary and Sal', what: "Two hard hats: the two men on Marta's line.",
        line: [[22, 58], [36, 57], [37, 43], [50, 31], [63, 43], [64, 57], [36, 57], [48, 56], ...S([50, 56], [50, 32], [50, 56]), [72, 58], [90, 57], [91, 43], [104, 31], [117, 43], [118, 57], [90, 57], [102, 56],
            ...S([104, 56], [104, 32], [104, 56]), [126, 58], [137, 55]] },
    { name: 'chapter-19', title: 'Chapter 19: Eleven, One, Zero', what: 'The circuit board he let a machine lay out.',
        line: [[28, 64], ...S([36, 62], [36, 18], [124, 18], [124, 62], [36, 62], [36, 32], [52, 32], [60, 40], [70, 40], [70, 32], [92, 32], [92, 50], [70, 50], [70, 40]), [80, 36],
            ...S([92, 36], [104, 36], [110, 29], [115, 29]), ...ring(118, 29, 2.8, 2.8, 180, 360, 6), ...S([113, 40], [108, 54], [97, 54], [92, 46])] },
    { name: 'chapter-20', title: 'Chapter 20: The Bottom of the Column', what: 'A tomato ("what are you doing on your knees in my tomatoes?").',
        line: [[84, 10], [82, 17], [80, 26], [72, 22], [78, 28], [69, 30], [80, 30], [91, 30], [82, 28], [88, 22], [80, 26], ...ring(80, 47, 23, 20, -90, 364, 14), [86, 30]] },
    { name: 'chapter-21', title: 'Chapter 21: Forty-One Views', what: 'A video on a screen, with its play button.',
        line: [...S([70, 28], [94, 38], [70, 48], [70, 28]), [60, 23], [48, 19], ...S([40, 18], [120, 18], [120, 58], [40, 58], [40, 18]), [36, 12]] },
    { name: 'chapter-22', title: 'Chapter 22: Two Slashes', what: 'The two slashes.',
        line: [[54, 68], [62, 44], [70, 17], [76, 13], [79, 19], [72, 44], [70, 62], [73, 69], [80, 66], [88, 44], [96, 17], [102, 12]] },
    { name: 'chapter-23', title: 'Chapter 23: Owner or Occupant', what: 'An envelope: the letter addressed to the owner or occupant.',
        line: [[30, 64], ...S([40, 60], [40, 22], [120, 22], [120, 60], [40, 60], [40, 22]), [60, 35], [80, 47], [100, 35], [120, 22], [127, 17]] },
    { name: 'chapter-24', title: 'Chapter 24: A Chair a Foot Closer', what: 'A chair.',
        line: [[34, 71], ...S([54, 70], [54, 14], [60, 14], [60, 42], [92, 42], [92, 70], [86, 70], [86, 48], [60, 48], [60, 70], [54, 70]), [76, 71], [108, 70], [122, 68]] },
    { name: 'chapter-25', title: 'Chapter 25: Long Enough to Laminate', what: 'The laminated repair card on its zip tie.',
        line: [[95, 12], [86, 7], [77, 12], [79, 25], ...ring(80, 29.5, 2.6, 2.6, -90, 360, 6), [72, 24], ...S([48, 24], [48, 64], [112, 64], [112, 24], [88, 24]), [100, 34], [58, 34], [58, 42], [100, 42], [100, 50], [70, 50]] },
    { name: 'chapter-26', title: 'Chapter 26: The Indignant Worm', what: 'The worm, up out of the ground.',
        line: [[24, 65], [42, 62], [58, 65], [70, 61], [73, 49], [65, 41], [62, 31], [69, 22], [81, 21], [88, 27], [86, 34], [82, 31]] },
    { name: 'pondwater', title: 'Pondwater', what: 'The pond, with a cattail.',
        line: [[28, 60], ...ring(74, 57, 40, 10, 180, 360, 12), [44, 57], ...ring(74, 57, 24, 5, 180, 330, 10), [104, 54], [112, 50], [114, 32], [114, 19], [112, 16], [112, 6], [116, 6], [116, 18], [114, 21], [115, 34],
            [122, 40], [127, 30]] },
    { name: 'chapter-27', title: 'Chapter 27: Blueprints of a Wall', what: 'A wall going up, course by course.',
        line: [[26, 68], ...S([36, 66], [124, 66], [124, 54], [96, 54], [96, 66], [96, 54], [64, 54], [64, 66], [64, 54], [36, 54], [36, 42], [50, 42], [50, 54], [50, 42], [80, 42], [80, 54], [80, 42], [104, 42], [104, 30],
            [88, 30], [88, 42], [88, 30], [60, 30], [60, 42], [60, 30], [36, 30], [36, 66])] },
    { name: 'chapter-28', title: 'Chapter 28: Hello, Ridge', what: 'The ridge, with a radio mast on it.',
        line: [[20, 66], [40, 56], [56, 60], [72, 45], [86, 37], ...S([88, 35], [88, 10]), [82, 15], [94, 15], [88, 15], [88, 21], [80, 25], [96, 25], ...S([88, 23], [88, 35]), [100, 43], [114, 53], [126, 50], [140, 62]] },
    { name: 'chapter-29', title: 'Chapter 29: Ink and Pencil', what: 'A bottle of ink and a pencil.',
        line: [[30, 68], [44, 66], ...S([48, 66], [48, 40], [58, 34], [58, 26], [76, 26], [76, 34], [86, 40], [86, 66], [48, 66]), [54, 58], ...S([56, 48], [78, 48], [78, 56], [56, 56]), [70, 62], [90, 66],
            ...S([98, 60], [120, 14], [128, 18], [106, 64], [98, 60], [97, 70], [106, 64])] },
    { name: 'chapter-30', title: 'Chapter 30: Item Seven', what: 'The agenda, with item seven circled.',
        line: [[44, 8], ...S([50, 12], [110, 12], [110, 68], [50, 68], [50, 12]), [58, 20], ...S([66, 28], [94, 28], [78, 56]), ...ring(80, 41, 24, 23, 95, 370, 12)] },
    { name: 'chapter-31', title: 'Chapter 31: Six Eggs on the Floor', what: 'A cracked egg.',
        line: [[80, 11], [94, 22], [101, 40], [98, 58], [87, 68], [73, 68], [62, 58], [59, 40], [66, 22], [80, 11], [77, 22], [85, 31], [74, 39], [87, 47], [76, 55], [83, 63]] },
    { name: 'chapter-32', title: 'Chapter 32: The Rubber Band', what: 'The notebook with a rubber band around it.',
        line: [[42, 70], ...S([50, 66], [50, 14], [110, 14], [110, 66], [50, 66], [58, 66], [58, 14]), [76, 13], ...S([96, 14], [96, 66], [101, 66], [101, 14]), [106, 9]] },
    { name: 'chapter-33', title: 'Chapter 33: A Poem About Tide Pools', what: 'A starfish in a tide pool.',
        line: [[22, 66], [34, 62], [46, 66], [56, 61], [64, 54], ...star(80, 40, 23, 9, -126), [70, 60], [84, 64], [100, 61], [114, 66], [126, 62], [138, 66]] },
    { name: 'chapter-34', title: 'Chapter 34: A Guy With Arms', what: 'One of the robot arms.',
        line: [[36, 69], ...S([52, 68], [52, 60], [76, 60], [76, 68]), [70, 62], [64, 60], [64, 51], ...ring(64, 46, 4.5, 4.5, 90, 360, 6), [67, 42], [72, 36], [84, 23], ...ring(89, 20, 4.5, 4.5, 150, 360, 6),
            [95, 23], [100, 27], [113, 36], [117, 38], [123, 33], [127, 38], [119, 42], [123, 49], [116, 47], [112, 40]] },
    { name: 'chapter-35', title: 'Chapter 35: Two Walnuts in One Fist', what: '"He cracked two walnuts in one fist and looked at the fire". The same drawing as the sample page.',
        line: [[29, 67], [46, 64], [44, 54], [46, 44], [52, 36], [56, 44], [60, 46], [62, 36], [60, 24], [62, 12], [70, 20], [76, 30], [78, 38], [82, 32],
            [84, 26], [90, 38], [92, 50], [88, 60], [80, 65], [70, 62], [64, 54], [66, 46], [70, 40], [74, 46], [77, 54], [74, 61], [68, 65], [56, 62], [46, 64],
            [70, 68], [94, 66], [104, 65], ...ring(113, 56.5, 8.5, 8, 100, 375, 9), [121, 65], [127, 65], ...ring(135, 58.5, 7, 6.5, 110, 372, 9), [146, 66], [151, 64]] },
    { name: 'chapter-36', title: 'Chapter 36: This Is the Gate', what: 'The gate.',
        line: [[26, 68], ...S([40, 70], [40, 22], [46, 22], [46, 32], [114, 32], [114, 22], [120, 22], [120, 70], [114, 70], [114, 60], [46, 60], [46, 46], [114, 46], [114, 60], [46, 32]), [40, 28]] },
    { name: 'chapter-37', title: 'Chapter 37: New Tape on an Old Gate', what: 'The gate post, with new tape tied on and blowing.',
        line: [[46, 70], ...S([70, 70], [70, 18], [78, 18], [78, 30]), [70, 34], [78, 38], [70, 42], [78, 44], [90, 38], [100, 44], [112, 38], [124, 42], [118, 48], [106, 46], [96, 50], [84, 46], ...S([78, 48], [78, 70]), [98, 70]] },
    { name: 'chapter-38', title: 'Chapter 38: A Truck Over a Cattle Guard', what: 'The truck.',
        line: [[18, 62], [30, 61], ...S([34, 60], [34, 44], [70, 44], [76, 30], [98, 30], [104, 44], [124, 46], [126, 60]), [120, 60], ...ring(108, 60, 8, 8, 0, 360, 9), [100, 60], [80, 61], [64, 60],
            ...ring(56, 60, 8, 8, 0, 360, 9), [48, 60], [34, 60], [80, 44], [80, 32]] },
    { name: 'chapter-39', title: "Chapter 39: It's Six Now", what: 'A clock at six.',
        line: [[74, 7], [80, 9], [80, 15], ...ring(80, 40, 26, 26, -90, 362, 14), [80, 18], [80, 35], ...ring(80, 39.5, 3.2, 3.2, -90, 360, 6), [80, 44], [80, 58]] },
    { name: 'epilogue', title: 'Epilogue', what: 'The step, with the phone face down on it ("turned the phone face down on the step").',
        line: [[20, 69], ...S([34, 68], [58, 68], [58, 54], [86, 54], [86, 40], [100, 40], [100, 36], [124, 36], [124, 40], [100, 40]), [124, 40], [136, 40], [142, 38]] },
];

// Drawings made for the sample page from the short scenes there, kept here as alternates.
export const ALTERNATES = [
    { name: 'alt-chapter-00-laptop', title: 'Chapter 0: Three Glasses Up', what: 'The laptop and the free beer on the bar (the sample page\'s drawing).',
        line: [[27, 65], [38, 63], [50, 55], [52, 55], [53, 38], [54, 22], [55, 21], [76, 20], [96, 21], [97, 22], [98, 38], [99, 54], [100, 55],
            [76, 56], [52, 55], [51, 56], [76, 57.5], [100, 56], [101, 56], [107, 60], [112, 63], [119, 63], [118, 48], [116, 33], ...ring(124, 32, 8, 2.6, 180, 360, 8),
            [117, 40], [124, 42], [131, 40], [132, 33], [130, 48], [129, 63], [139, 61]] },
    { name: 'alt-chapter-29-pot', title: 'Chapter 29: Ink and Pencil', what: 'The grange kitchen\'s pot and a potato (the sample page\'s drawing).',
        line: [[29, 62], [44, 64], [70, 65], [96, 65], [106, 62], [108, 54], [109, 44], [110, 37], [118, 37], [122, 42], [119, 47], [110, 46], [110, 36], [108, 33],
            [96, 33], [86, 33], [82, 30], [86, 24], [80, 18], [86, 11], [82, 6], [78, 11], [74, 18], [80, 24], [74, 30], [70, 33], [60, 33], [48, 33], [46, 36],
            [46, 46], [37, 47], [34, 42], [38, 37], [46, 37], [47, 46], [48, 56], [51, 63], [58, 65], [100, 72], [126, 64], [128, 58], [134, 55], [141, 57], [142, 62], [136, 65], [129, 64], [140, 66], [149, 63]] },
];

// ---- the pen ---------------------------------------------------------------------------------------------------
function penPath(points, seed, wobble = 0.6) {
    let x = 0;
    for (const ch of String(seed)) x = (x * 31 + ch.charCodeAt(0)) >>> 0;
    const rand = () => { x = (x * 1664525 + 1013904223) >>> 0; return x / 4294967296 - 0.5; };
    const p = points.map(([a, b]) => [a + rand() * 2 * wobble, b + rand() * 2 * wobble]);
    const n = p.length;
    const at = (k) => p[Math.max(0, Math.min(n - 1, k))];
    const out = [];
    for (let k = 0; k < n - 1; k++) {
        const [p0, p1, p2, p3] = [at(k - 1), at(k), at(k + 1), at(k + 2)];
        const steps = Math.max(2, Math.ceil(Math.hypot(p2[0] - p1[0], p2[1] - p1[1]) / 0.9));
        for (let t = 0; t < steps; t++) {
            const u = t / steps;
            const q = (i) => 0.5 * ((2 * p1[i]) + (-p0[i] + p2[i]) * u + (2 * p0[i] - 5 * p1[i] + 4 * p2[i] - p3[i]) * u * u + (-p0[i] + 3 * p1[i] - 3 * p2[i] + p3[i]) * u * u * u);
            out.push([q(0), q(1)]);
        }
    }
    out.push(p[n - 1]);
    return { samples: out, rand };
}
/** The line as ink: slower in a turn, so more ink there; thin on a straight pull; a blot where the pen sets down and a
    flick where it lifts. Returns the filled outline, and the centre line a page can draw along to uncover it. */
export function inkStroke(points, seed) {
    const { samples: c, rand } = penPath(points, seed);
    const n = c.length;
    const r = (v) => Math.round(v * 100) / 100;
    const len = [0];
    for (let k = 1; k < n; k++) len.push(len[k - 1] + Math.hypot(c[k][0] - c[k - 1][0], c[k][1] - c[k - 1][1]));
    const total = len[n - 1];
    const dir = c.map((_, k) => { const a = c[Math.max(0, k - 2)], b = c[Math.min(n - 1, k + 2)]; return Math.atan2(b[1] - a[1], b[0] - a[0]); });
    const turn = dir.map((_, k) => {
        let d = dir[Math.min(n - 1, k + 3)] - dir[Math.max(0, k - 3)];
        while (d > Math.PI) d -= 2 * Math.PI;
        while (d < -Math.PI) d += 2 * Math.PI;
        return Math.min(1, Math.abs(d) / 1.1);
    });
    const smooth = (arr, w) => arr.map((_, k) => { let t = 0, m = 0; for (let j = -w; j <= w; j++) { const v = arr[k + j]; if (v !== undefined) { t += v; m += 1; } } return t / m; });
    const slow = smooth(smooth(turn, 6), 6);
    const knots = Array.from({ length: Math.ceil(total / 14) + 2 }, () => rand());
    const drift = len.map((l) => { const f = l / 14, i = Math.floor(f), u = f - i, e = u * u * (3 - 2 * u); return knots[i] * (1 - e) + knots[i + 1] * e; });
    const width = c.map((_, k) => {
        let w = 0.62 + 1.25 * slow[k] + 0.7 * drift[k];
        const fromEnd = total - len[k];
        if (len[k] < 2.2) w *= 1.25 + 0.5 * (1 - len[k] / 2.2);
        if (fromEnd < 9) w *= 0.18 + 0.82 * Math.pow(fromEnd / 9, 0.7);
        return Math.max(0.3, w);
    });
    const left = [], right = [];
    c.forEach(([px, py], k) => {
        const nx = -Math.sin(dir[k]), ny = Math.cos(dir[k]), h = width[k] / 2;
        left.push(`${r(px + nx * h)} ${r(py + ny * h)}`);
        right.push(`${r(px - nx * h)} ${r(py - ny * h)}`);
    });
    return { ink: `M${left.join('L')}L${right.reverse().join('L')}z`, line: `M${c.map(([a, b]) => `${r(a)} ${r(b)}`).join('L')}` };
}

// ---- write the files -------------------------------------------------------------------------------------------
if (process.argv[1] === fileURLToPath(import.meta.url)) {
    mkdirSync(join(HERE, 'svg'), { recursive: true });
    const cells = [];
    for (const d of [...DRAWINGS, ...ALTERNATES]) {
        const { ink } = inkStroke(d.line, d.name);
        const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 80" role="img" aria-label="${d.what.replace(/"/g, '&quot;')}"><path fill="currentColor" d="${ink}"/></svg>\n`;
        writeFileSync(join(HERE, 'svg', `${d.name}.svg`), svg);
        cells.push(`<figure>${svg}<figcaption><b>${d.title}</b><br>${d.what.replace(/</g, '&lt;')}</figcaption></figure>`);
    }
    writeFileSync(join(HERE, 'sheet.html'), `<!doctype html><meta charset="utf-8"><title>Chapter drawings</title>
<style>body{margin:24px;background:#f4ede1;color:#1a1410;font:14px/1.35 Georgia,serif}main{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:22px 18px}
figure{margin:0}svg{display:block;width:100%;height:auto}figcaption{text-align:center;font-size:12px;color:#5a4a3c}b{color:#1a1410;font-size:13px}</style>
<main>${cells.join('\n')}</main>\n`);
    console.log(`${DRAWINGS.length} drawings and ${ALTERNATES.length} alternates written.`);
}
