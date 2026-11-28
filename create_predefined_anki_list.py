# dürfen, müssen
# Only modal and auxillary verbs need simple past
# All else do not!
# Model Verbs do not have imperative and auxillary verbs do
verbs = """
⊙Ich sein müde.;Ich bin müde.;sein Indikativ_Präsens ich Present
⊙Du sein spät dran.;Du bist spät dran.;sein Indikativ_Präsens du Present
⊙Er sein hier.;Er ist hier.;sein Indikativ_Präsens er/sie/es Present
⊙Wir sein glücklich.;Wir sind glücklich.;sein Indikativ_Präsens wir Present
⊙Ihr sein bereit.;Ihr seid bereit.;sein Indikativ_Präsens ihr Present
⊙Sie sein Ärzte.;Sie sind Ärzte.;sein Indikativ_Präsens sie Present
Sie ___ schon da ___. (Perfekt: sein);Sie ist schon da gewesen.;sein Indikativ_Perfekt er/sie/es Present_Perfect
←Ich sein gestern im Park.;Ich war gestern im Park.;sein Indikativ_Präteritum ich Simple_Past
←Du sein vor einer Stunde hier.;Du warst vor einer Stunde hier.;sein Indikativ_Präteritum du Simple_Past
←Er sein letzte Woche krank.;Er war letzte Woche krank.;sein Indikativ_Präteritum er/sie/es Simple_Past
←Wir sein in der Vergangenheit glücklich.;Wir waren in der Vergangenheit glücklich.;sein Indikativ_Präteritum wir Simple_Past
←Ihr sein gestern Abend bereit.;Ihr wart gestern Abend bereit.;sein Indikativ_Präteritum ihr Simple_Past
←Sie sein früher Ärzte.;Sie waren früher Ärzte.;sein Indikativ_Präteritum sie Simple_Past
Was würdest du tun, wenn ich du sein?;Was würdest du tun, wenn ich du wäre?;sein Konjunktiv_II ich Subjunctive_II
Was würdest du tun, wenn du ich sein?;Was würdest du tun, wenn du ich wärest?;sein Konjunktiv_II du Subjunctive_II
Was würdest du tun, wenn er hier sein?;Was würdest du tun, wenn er hier wäre?;sein Konjunktiv_II er/sie/es Subjunctive_II
Was würdest du tun, wenn wir glücklich sein?;Was würdest du tun, wenn wir glücklich wären?;sein Konjunktiv_II wir Subjunctive_II
Was würdest du tun, wenn ihr bereit sein?;Was würdest du tun, wenn ihr bereit wäret?;sein Konjunktiv_II ihr Subjunctive_II
Was würdest du tun, wenn Sie Ärzte sein?;Was würdest du tun, wenn Sie Ärzte wären?;sein Konjunktiv_II sie Subjunctive_II
Sein glücklich!;Sei glücklich!;sein Imperativ du Imperative

⊙Ich haben einen Hund.;Ich habe einen Hund.;haben Indikativ_Präsens ich Present
⊙Du haben ein Buch.;Du hast ein Buch.;haben Indikativ_Präsens du Present
⊙Es haben ein Problem.;Es hat ein Problem.;haben Indikativ_Präsens er/sie/es Present
⊙Wir haben eine Idee.;Wir haben eine Idee.;haben Indikativ_Präsens wir Present
⊙Ihr haben Zeit.;Ihr habt Zeit.;haben Indikativ_Präsens ihr Present
⊙Sie haben Geld.;Sie haben Geld.;haben Indikativ_Präsens sie Present
Nachdem sie gegessen hatte, haben sie sich wohl gefühlt.;Nachdem sie gegessen hatte, hat sie sich wohlgefühlt.;haben Indikativ_Perfekt er/sie/es Present_Perfect
←Ich haben gestern einen freien Tag.;Ich hatte gestern einen freien Tag.;haben Indikativ_Präteritum ich Simple_Past
←Du haben letztes Jahr ein Auto.;Du hattest letztes Jahr ein Auto.;haben Indikativ_Präteritum du Simple_Past
←Es haben vor zwei Tagen ein Problem.;Es hatte vor zwei Tagen ein Problem.;haben Indikativ_Präteritum er/sie/es Simple_Past
←Wir haben in der Kindheit viel Spaß.;Wir hatten in der Kindheit viel Spaß.;haben Indikativ_Präteritum wir Simple_Past
←Ihr haben gestern Zeit für mich.;Ihr hattet gestern Zeit für mich.;haben Indikativ_Präteritum ihr Simple_Past
←Sie haben im letzten Monat viel Arbeit.;Sie hatten im letzten Monat viel Arbeit.;haben Indikativ_Präteritum sie Simple_Past
Was wäre, wenn ich mehr Zeit haben?;Was wäre, wenn ich mehr Zeit hätte?;haben Konjunktiv_II ich Subjunctive_II
Was wäre, wenn du ein Buch haben?;Was wäre, wenn du ein Buch hättest?;haben Konjunktiv_II du Subjunctive_II
Was wäre, wenn es ein Problem haben?;Was wäre, wenn es ein Problem hätte?;haben Konjunktiv_II er/sie/es Subjunctive_II
Was wäre, wenn wir eine Idee haben?;Was wäre, wenn wir eine Idee hätten?;haben Konjunktiv_II wir Subjunctive_II
Was wäre, wenn ihr Zeit haben?;Was wäre, wenn ihr Zeit hättet?;haben Konjunktiv_II ihr Subjunctive_II
Was wäre, wenn Sie Geld haben?;Was wäre, wenn Sie Geld hätten?;haben Konjunktiv_II sie Subjunctive_II
Haben Geduld!;Hab Geduld!;haben Imperativ du Imperative

⊙Ich werden Lehrer.;Ich werde Lehrer.;werden Indikativ_Präsens ich Present
⊙Du werden schneller.;Du wirst schneller.;werden Indikativ_Präsens du Present
⊙Er werden müde.;Er wird müde.;werden Indikativ_Präsens er/sie/es Present
⊙Wir werden alt.;Wir werden alt.;werden Indikativ_Präsens wir Present
⊙Ihr werden besser.;Ihr werdet besser.;werden Indikativ_Präsens ihr Present
⊙Sie werden reich.;Sie werden reich.;werden Indikativ_Präsens sie Present
Sie ___ Ärztin ___. (Perfekt: werden);Sie ist Ärztin geworden.;werden Indikativ_Perfekt er/sie/es Present_Perfect
←Ich werden gestern Vater.;Ich wurde gestern Vater.;werden Indikativ_Präteritum ich Simple_Past
←Du werden vor einer Woche schneller.;Du wurdest vor einer Woche schneller.;werden Indikativ_Präteritum du Simple_Past
←Er werden gestern Abend müde.;Er wurde gestern Abend müde.;werden Indikativ_Präteritum er/sie/es Simple_Past
←Wir werden mit der Zeit ruhiger.;Wir wurden mit der Zeit ruhiger.;werden Indikativ_Präteritum wir Simple_Past
←Ihr werden im letzten Spiel besser.;Ihr wurdet im letzten Spiel besser.;werden Indikativ_Präteritum ihr Simple_Past
←Sie werden damals reich.;Sie wurden damals reich.;werden Indikativ_Präteritum sie Simple_Past
Was wäre, wenn ich ein Vogel werden?;Was wäre, wenn ich ein Vogel würde?;werden Konjunktiv_II ich Subjunctive_II
Was wäre, wenn du schneller werden?;Was wäre, wenn du schneller würdest?;werden Konjunktiv_II du Subjunctive_II
Was wäre, wenn er müde werden?;Was wäre, wenn er müde würde?;werden Konjunktiv_II er/sie/es Subjunctive_II
Was wäre, wenn wir alt werden?;Was wäre, wenn wir alt würden?;werden Konjunktiv_II wir Subjunctive_II
Was wäre, wenn ihr besser werden?;Was wäre, wenn ihr besser würdet?;werden Konjunktiv_II ihr Subjunctive_II
Was wäre, wenn sie reich werden?;Was wäre, wenn sie reich würden?;werden Konjunktiv_II sie Subjunctive_II
Werden besser!;Werde besser!;werden Imperativ du Imperative

⊙Ich dürfen nach Hause gehen.;Ich darf nach Hause gehen.;dürfen Indikativ_Präsens ich Present
⊙Du dürfen im Park spielen.;Du darfst im Park spielen.;dürfen Indikativ_Präsens du Present
⊙Er dürfen einen Kuchen essen.;Er darf einen Kuchen essen.;dürfen Indikativ_Präsens er/sie/es Present
⊙Wir dürfen jetzt gehen.;Wir dürfen jetzt gehen.;dürfen Indikativ_Präsens wir Present
⊙Ihr dürfen das Auto benutzen.;Ihr dürft das Auto benutzen.;dürfen Indikativ_Präsens ihr Present
⊙Sie dürfen die Einrichtungen nutzen.;Sie dürfen die Einrichtungen nutzen.;dürfen Indikativ_Präsens sie Present
Sie ___ ins Kino gehen ___. (Perfekt: dürfen);Sie hat ins Kino gehen dürfen.;dürfen Indikativ_Perfekt er/sie/es Present_Perfect
←Ich dürfen gestern allein nach Hause gehen.;Ich durfte gestern allein nach Hause gehen.;dürfen Indikativ_Präteritum ich Simple_Past
←Du dürfen ohne Erlaubnis ausgehen.;Du durftest ohne Erlaubnis ausgehen.;dürfen Indikativ_Präteritum du Simple_Past
←Er dürfen das Spiel nicht sehen.;Er durfte das Spiel nicht sehen.;dürfen Indikativ_Präteritum er/sie/es Simple_Past
←Wir dürfen bei der Party bleiben.;Wir durften bei der Party bleiben.;dürfen Indikativ_Präteritum wir Simple_Past
←Ihr dürfen die Süßigkeiten essen.;Ihr durftet die Süßigkeiten essen.;dürfen Indikativ_Präteritum ihr Simple_Past
←Sie dürfen den Film sehen.;Sie durften den Film sehen.;dürfen Indikativ_Präteritum sie Simple_Past
Was wäre, wenn ich das machen dürfen?;Was wäre, wenn ich das machen dürfte?;dürfen Konjunktiv_II ich Subjunctive_II
Was wäre, wenn du hier bleiben dürfen?;Was wäre, wenn du hier bleiben dürftest?;dürfen Konjunktiv_II du Subjunctive_II
Was wäre, wenn er die Prüfung nochmal schreiben dürfen?;Was wäre, wenn er die Prüfung nochmal schreiben dürfte?;dürfen Konjunktiv_II er/sie/es Subjunctive_II
Was wäre, wenn wir wählen dürfen?;Was wäre, wenn wir wählen dürften?;dürfen Konjunktiv_II wir Subjunctive_II
Was wäre, wenn ihr mehr Freiheit haben dürfen?;Was wäre, wenn ihr mehr Freiheit haben dürftet?;dürfen Konjunktiv_II ihr Subjunctive_II
Was wäre, wenn sie kommen dürfen?;Was wäre, wenn sie kommen dürften?;dürfen Konjunktiv_II sie Subjunctive_II

⊙Ich müssen früh schlafen gehen.;Ich muss früh schlafen gehen.;müssen Indikativ_Präsens ich Present
⊙Du müssen deine Hausaufgaben machen.;Du musst deine Hausaufgaben machen.;müssen Indikativ_Präsens du Present
⊙Er müssen gesund essen.;Er muss gesund essen.;müssen Indikativ_Präsens er/sie/es Present
⊙Wir müssen jetzt gehen.;Wir müssen jetzt gehen.;müssen Indikativ_Präsens wir Present
⊙Ihr müssen mehr Sport treiben.;Ihr müsst mehr Sport treiben.;müssen Indikativ_Präsens ihr Present
⊙Sie müssen pünktlich sein.;Sie müssen pünktlich sein.;müssen Indikativ_Präsens sie Present
Sie ___ die Aufgabe erledigen ___. (Perfekt: müssen);Sie hat die Aufgabe erledigen müssen.;müssen Indikativ_Perfekt er/sie/es Present_Perfect
←Ich müssen früh schlafen gehen.;Ich musste früh schlafen gehen.;müssen Indikativ_Präteritum ich Simple_Past
←Du müssen deine Hausaufgaben machen.;Du musstest deine Hausaufgaben machen.;müssen Indikativ_Präteritum du Simple_Past
←Er müssen zum Arzt gehen.;Er musste zum Arzt gehen.;müssen Indikativ_Präteritum er/sie/es Simple_Past
←Wir müssen das Projekt fertigstellen.;Wir mussten das Projekt fertigstellen.;müssen Indikativ_Präteritum wir Simple_Past
←Ihr müssen pünktlich sein.;Ihr musstet pünktlich sein.;müssen Indikativ_Präteritum ihr Simple_Past
←Sie müssen die Regeln befolgen.;Sie mussten die Regeln befolgen.;müssen Indikativ_Präteritum sie Simple_Past
Was wäre, wenn ich das Buch lesen müssen?;Was wäre, wenn ich das Buch lesen müsste?;müssen Konjunktiv_II ich Subjunctive_II
Was wäre, wenn du früher aufstehen müssen?;Was wäre, wenn du früher aufstehen müsstest?;müssen Konjunktiv_II du Subjunctive_II
Was wäre, wenn er uns helfen müssen?;Was wäre, wenn er uns helfen müsste?;müssen Konjunktiv_II er/sie/es Subjunctive_II
Was wäre, wenn wir die Prüfung nochmal machen müssen?;Was wäre, wenn wir die Prüfung nochmal machen müssten?;müssen Konjunktiv_II wir Subjunctive_II
Was wäre, wenn ihr schneller arbeiten müssen?;Was wäre, wenn ihr schneller arbeiten müsstet?;müssen Konjunktiv_II ihr Subjunctive_II
Was wäre, wenn sie die Wahrheit sagen müssen?;Was wäre, wenn sie die Wahrheit sagen müssten?;müssen Konjunktiv_II sie Subjunctive_II

⊙Ich können schwimmen.;Ich kann schwimmen.;können Indikativ_Präsens ich Present
⊙Du können ein Auto fahren.;Du kannst ein Auto fahren.;können Indikativ_Präsens du Present
⊙Er können Deutsch sprechen.;Er kann Deutsch sprechen.;können Indikativ_Präsens er/sie/es Present
⊙Wir können das Problem lösen.;Wir können das Problem lösen.;können Indikativ_Präsens wir Present
⊙Ihr können uns helfen.;Ihr könnt uns helfen.;können Indikativ_Präsens ihr Present
⊙Sie können uns helfen.;Sie können uns helfen.;können Indikativ_Präsens sie Present
Er ___ Klavier spielen ___. (Perfekt: können);Er hat Klavier spielen können.;können Indikativ_Perfekt er/sie/es Present_Perfect
←Ich können schwimmen lernen.;Ich konnte schwimmen lernen.;können Indikativ_Präteritum ich Simple_Past
←Du können das Rätsel lösen.;Du konntest das Rätsel lösen.;können Indikativ_Präteritum du Simple_Past
←Er können den Berg besteigen.;Er konnte den Berg besteigen.;können Indikativ_Präteritum er/sie/es Simple_Past
←Wir können uns treffen.;Wir konnten uns treffen.;können Indikativ_Präteritum wir Simple_Past
←Ihr können das Spiel gewinnen.;Ihr konntet das Spiel gewinnen.;können Indikativ_Präteritum ihr Simple_Past
←Sie können eine Reise machen.;Sie konnten eine Reise machen.;können Indikativ_Präteritum sie Simple_Past
Was wäre, wenn ich fliegen können?;Was wäre, wenn ich fliegen könnte?;können Konjunktiv_II ich Subjunctive_II
Was wäre, wenn du das verstehen können?;Was wäre, wenn du das verstehen könntest?;können Konjunktiv_II du Subjunctive_II
Was wäre, wenn er uns sehen können?;Was wäre, wenn er uns sehen könnte?;können Konjunktiv_II er/sie/es Subjunctive_II
Was wäre, wenn wir das kaufen können?;Was wäre, wenn wir das kaufen könnten?;können Konjunktiv_II wir Subjunctive_II
Was wäre, wenn ihr kommen können?;Was wäre, wenn ihr kommen könntet?;können Konjunktiv_II ihr Subjunctive_II
Was wäre, wenn sie es ändern können?;Was wäre, wenn sie es ändern könnten?;können Konjunktiv_II sie Subjunctive_II

⊙Ich sollen die Hausaufgaben machen.;Ich soll die Hausaufgaben machen.;sollen Indikativ_Präsens ich Present
⊙Du sollen früher schlafen.;Du sollst früher schlafen.;sollen Indikativ_Präsens du Present
⊙Er sollen den Bericht lesen.;Er soll den Bericht lesen.;sollen Indikativ_Präsens er/sie/es Present
⊙Wir sollen gesünder essen.;Wir sollen gesünder essen.;sollen Indikativ_Präsens wir Present
⊙Ihr sollen mehr Sport treiben.;Ihr sollt mehr Sport treiben.;sollen Indikativ_Präsens ihr Present
⊙Sie sollen pünktlich sein.;Sie sollen pünktlich sein.;sollen Indikativ_Präsens sie Present
Er ___ den Bericht schreiben ___. (Perfekt: sollen);Er hat den Bericht schreiben sollen.;sollen Indikativ_Perfekt er/sie/es Present_Perfect
←Ich sollen früher ankommen.;Ich sollte früher ankommen.;sollen Indikativ_Präteritum ich Simple_Past
←Du sollen mir helfen.;Du solltest mir helfen.;sollen Indikativ_Präteritum du Simple_Past
←Er sollen das Buch lesen.;Er sollte das Buch lesen.;sollen Indikativ_Präteritum er/sie/es Simple_Past
←Wir sollen zusammenarbeiten.;Wir sollten zusammenarbeiten.;sollen Indikativ_Präteritum wir Simple_Past
←Ihr sollen warten.;Ihr solltet warten.;sollen Indikativ_Präteritum ihr Simple_Past
←Sie sollen die Anweisungen befolgen.;Sie sollten die Anweisungen befolgen.;sollen Indikativ_Präteritum sie Simple_Past
Was wäre, wenn ich mehr lernen sollen?;Was wäre, wenn ich mehr lernen sollte?;sollen Konjunktiv_II ich Subjunctive_II
Was wäre, wenn du zuhause bleiben sollen?;Was wäre, wenn du zuhause bleiben solltest?;sollen Konjunktiv_II du Subjunctive_II
Was wäre, wenn er früher schlafen gehen sollen?;Was wäre, wenn er früher schlafen gehen sollte?;sollen Konjunktiv_II er/sie/es Subjunctive_II
Was wäre, wenn wir Hilfe suchen sollen?;Was wäre, wenn wir Hilfe suchen sollten?;sollen Konjunktiv_II wir Subjunctive_II
Was wäre, wenn ihr das Angebot annehmen sollen?;Was wäre, wenn ihr das Angebot annehmen solltet?;sollen Konjunktiv_II ihr Subjunctive_II
Was wäre, wenn sie entscheiden sollen?;Was wäre, wenn sie entscheiden sollten?;sollen Konjunktiv_II sie Subjunctive_II

⊙Ich wollen ein Eis essen.;Ich will ein Eis essen.;wollen Indikativ_Präsens ich Present
⊙Du wollen ins Kino gehen.;Du willst ins Kino gehen.;wollen Indikativ_Präsens du Present
⊙Er wollen ein neues Auto kaufen.;Er will ein neues Auto kaufen.;wollen Indikativ_Präsens er/sie/es Present
⊙Wir wollen verreisen.;Wir wollen verreisen.;wollen Indikativ_Präsens wir Present
⊙Ihr wollen das Spiel gewinnen.;Ihr wollt das Spiel gewinnen.;wollen Indikativ_Präsens ihr Present
⊙Sie wollen die Welt sehen.;Sie wollen die Welt sehen.;wollen Indikativ_Präsens sie Present
Sie ___ reisen ___. (Perfekt: wollen);Sie hat reisen wollen.;wollen Indikativ_Perfekt er/sie/es Present_Perfect
←Ich wollen ein Eis essen.;Ich wollte ein Eis essen.;wollen Indikativ_Präteritum ich Simple_Past
←Du wollen ins Kino gehen.;Du wolltest ins Kino gehen.;wollen Indikativ_Präteritum du Simple_Past
←Er wollen ein Auto kaufen.;Er wollte ein Auto kaufen.;wollen Indikativ_Präteritum er/sie/es Simple_Past
←Wir wollen verreisen.;Wir wollten verreisen.;wollen Indikativ_Präteritum wir Simple_Past
←Ihr wollen das Spiel sehen.;Ihr wolltet das Spiel sehen.;wollen Indikativ_Präteritum ihr Simple_Past
←Sie wollen ein neues Haus bauen.;Sie wollten ein neues Haus bauen.;wollen Indikativ_Präteritum sie Simple_Past
Was wäre, wenn ich die Welt bereisen wollen?;Was wäre, wenn ich die Welt bereisen wollte?;wollen Konjunktiv_II ich Subjunctive_II
Was wäre, wenn du das Problem lösen wollen?;Was wäre, wenn du das Problem lösen wolltest?;wollen Konjunktiv_II du Subjunctive_II
Was wäre, wenn er mitkommen wollen?;Was wäre, wenn er mitkommen wollte?;wollen Konjunktiv_II er/sie/es Subjunctive_II
Was wäre, wenn wir gewinnen wollen?;Was wäre, wenn wir gewinnen wollten?;wollen Konjunktiv_II wir Subjunctive_II
Was wäre, wenn ihr teilnehmen wollen?;Was wäre, wenn ihr teilnehmen wolltet?;wollen Konjunktiv_II ihr Subjunctive_II
Was wäre, wenn sie es versuchen wollen?;Was wäre, wenn sie es versuchen wollten?;wollen Konjunktiv_II sie Subjunctive_II

⊙Ich mögen Schokolade.;Ich mag Schokolade.;mögen Indikativ_Präsens ich Present
⊙Du mögen Fußball.;Du magst Fußball.;mögen Indikativ_Präsens du Present
⊙Er mögen Bücher.;Er mag Bücher.;mögen Indikativ_Präsens er/sie/es Present
⊙Wir mögen das Theater.;Wir mögen das Theater.;mögen Indikativ_Präsens wir Present
⊙Ihr mögen das neue Restaurant.;Ihr mögt das neue Restaurant.;mögen Indikativ_Präsens ihr Present
⊙Sie mögen Reisen.;Sie mögen Reisen.;mögen Indikativ_Präsens sie Present
Er ___ den Film sehr ___. (Perfekt: mögen);Er hat den Film sehr gemocht.;mögen Indikativ_Perfekt er/sie/es Present_Perfect
←Ich mögen Schokolade.;Ich mochte Schokolade.;mögen Indikativ_Präteritum ich Simple_Past
←Du mögen Fußball.;Du mochtest Fußball.;mögen Indikativ_Präteritum du Simple_Past
←Er mögen Bücher.;Er mochte Bücher.;mögen Indikativ_Präteritum er/sie/es Simple_Past
←Wir mögen das Kino.;Wir mochten das Kino.;mögen Indikativ_Präteritum wir Simple_Past
←Ihr mögen das Konzert.;Ihr mochtet das Konzert.;mögen Indikativ_Präteritum ihr Simple_Past
←Sie mögen Reisen.;Sie mochten Reisen.;mögen Indikativ_Präteritum sie Simple_Past
Ich mögen Kuchen essen.;Ich möchte Kuchen essen.;mögen Konjunktiv_II ich Subjunctive_II
Du mögen schwimmen gehen.;Du möchtest schwimmen gehen.;mögen Konjunktiv_II du Subjunctive_II
Er mögen uns besuchen.;Er möchte uns besuchen.;mögen Konjunktiv_II er/sie/es Subjunctive_II
Wir mögen eine Party haben.;Wir möchten eine Party haben.;mögen Konjunktiv_II wir Subjunctive_II
Ihr mögen das Spiel spielen.;Ihr möchtet das Spiel spielen.;mögen Konjunktiv_II ihr Subjunctive_II
Sie mögen mehr Freizeit haben.;Sie möchten mehr Freizeit haben.;mögen Konjunktiv_II sie Subjunctive_II
"""

file_path = "ankipredefinedlist.txt"

with open(file_path, "w", encoding="utf-8") as file:
    file.write(verbs)
