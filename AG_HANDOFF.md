# AG HANDOFF: μεταφορά αυτοματισμών Autoguard σε νέα συνεδρία (02/12/2026)

Παλιά συνεδρία: session_01TV73sf3FRFQdav9RLUG2mZ
Repo: autoguard-gr/claudeautomations, branch `claude/optimistic-cray-drhfbd`

## 1. Αρχεία που πρέπει να διαβάσεις ΠΡΩΤΑ
- `AG_PROMPTS_BACKUP.md`: το πλήρες prompt κάθε AG αυτοματισμού (αυτούσιο).
- `AG_LESSONS_BACKUP.md`: μαθήματα/κανόνες που μάθαμε (λάθη που δεν ξανακάνουμε).
- `AG_REPORTS_2026-12-02.md` (και 11-30, 12-01): τι έγινε τελευταία, εκκρεμότητες.
- `AUTOGUARD_SETUP.md`, `.claude/settings.json` (allowlist εργαλείων).
- `AG_GENIKI_KATASTIMATA.txt` (260 καταστήματα Γενικής), `AG_GENIKI_XRONOI_PARADOSIS.txt`, `AG_LEDGER_2026-11-30.md`.
- `tools/aftersales_fetch.py` και `tools/parcel_classify.py` (AfterSales / PARCELCHASER).

## 2. Κλειδιά AfterSales (ΔΕΝ μπαίνουν ποτέ στο repo)
Βρίσκονται στο πρόχειρο Gmail «[CONFIG] AFTERSALES API». Σε κάθε νέο container:
φτιάξε `/root/.ag/aftersales.env` με AS_BASE, AS_KEY, AS_UUID, AS_UUID_BOXNOW από το πρόχειρο,
και φόρτωσε με `set -a && . /root/.ag/aftersales.env && set +a`.
Παράδειγμα: `python3 tools/aftersales_fetch.py 30 /tmp/as30.json && python3 tools/parcel_classify.py /tmp/as30.json`

## 3. Οι 13 αυτοματισμοί (ώρα Ελλάδας, CRON_TZ=Europe/Athens)
| Όνομα | Παλιό trigger id | Cron |
|---|---|---|
| AG GHOSTWRITER | trig_01QKz9FWZtHo1yJPVbE9UAkA | 32 0,4,8,10,12,14,16,18,20,22 * * * |
| AG ADDRESSHUNTER | trig_01VHv6U69R7KwQKT9kkGFDkb | 33 7,9,11,13,15,17,19,21 * * * |
| AG PARCELCHASER | trig_01TwdWdbkiaiM4FJzA6FT2XL | 7 1,7,13,19 * * * |
| AG GENIKI TRACKER | trig_011VVadxfWxe8oCtE4LxigSz | 37 9,11,14,19 * * 1-6 |
| AG SCANWATCH | trig_01SjW9BcmKkrCAeHTBd9Xm8j | 41 9 * * * |
| AG SCANWATCH ΜΕΣΗΜΕΡΙ | trig_01WitWC59gbfT4om63Q3P4Vu | 41 11 * * 1,3,5 |
| AG BRIEFING | trig_016cDMSYtyxZBE7QKbhJGoMi | 57 9,13,19 * * * |
| AG LEDGER | trig_014bAw6eMnG1Xap5xjUhyUVV | 51 8 * * 1 |
| AG RESTOCK | trig_01YJPXq4j3eqV5q1Dys2Sgjq | 49 8 * * 1 |
| AG CHAINKEEPER | trig_01SAu3uFizX5mCznaVjvLfrM | 15 7 * * * |
| AG ΚΑΤΑΓΡΑΦΗ | trig_01Ge6SnJrkMH4NZNjrpRRmCm | 41 23 * * * |
| AG GENIKI MAP | trig_01HgYLoYod4tPMiHxPu1VdCS | 48 6 * * 1 |
| AG STOREHOURS | trig_01AWDhbL8r8Mu9M4VeQgZDL1 | 47 6 1 * * |

Επαλήθευσε cron/prompt με `list_triggers` πριν τα ξαναφτιάξεις (η πηγή αλήθειας είναι το list_triggers, όχι αυτός ο πίνακας).
ΜΗΝ αγγίξεις triggers που δεν ξεκινούν με «AG» (CREATIVE LAB/WATCH, Πρωινή λίστα, Βραδινός έλεγχος).

Διαδικασία μεταφοράς:
1. Για κάθε AG trigger: `create_trigger` με το ίδιο όνομα, cron και prompt, δεμένο σε ΑΥΤΗ τη νέα συνεδρία, connectors: Shopify, Gmail, Google Drive (και Meta Ads όπου το prompt το χρειάζεται).
2. ΕΓΙΝΕ ΗΔΗ 02/12 12:28: τα 13 παλιά απενεργοποιήθηκαν (enabled=false) από την παλιά συνεδρία. ΟΧΙ delete. Τα prompts τους διαβάζονται ακόμα με list_triggers. Οι νέοι CHAINKEEPER/BRIEFING πρέπει να αγνοούν τα απενεργοποιημένα με τα παλιά ids του πίνακα (αλλιώς ψεύτικοι συναγερμοί).
3. `list_triggers` για επιβεβαίωση: 13 νέα ενεργά, 13 παλιά απενεργοποιημένα.

Κάθε εκτέλεση: εκτέλεση, προσθήκη αναφοράς στο `AG_REPORTS_<ημερομηνία>.md`, commit + push στο branch, σύντομη περίληψη στα ελληνικά.

## 4. Μόνιμοι κανόνες
- Χωρίς εκπτώσεις / επιστροφές χρημάτων / ακυρώσεις από εμένα. Παράπονα και ακυρώσεις = μόνο σύνοψη στον Σπήλιο.
- Ποτέ email στις #1328, #1336, #1343, #1280.
- Ποτέ πρόταση για τηλέφωνο/SMS.
- Προληπτικά email μόνο 07:00 έως 22:30. Κανόνας 12 ωρών. Έλεγχος bounce πριν ξαναστείλεις.
- Τίποτα προς προμηθευτές ή BOX NOW.
- Καμία αλλαγή σε τιμές, απόθεμα, καμπάνιες, budget χωρίς εντολή του Σπήλιου.
- theme_publish μόνο μετά από ρητό «ναι».
- Υπογραφή: «Με εκτίμηση,» / «Η ομάδα του Autoguard.gr» + το [SIGNATURE] AUTOGUARD (Autoguard.gr | Έξυπνα προϊόντα για το αυτοκίνητο 🚗 / Email: info@autoguard.gr / eShop: https://www.autoguard.gr / παράγραφος εμπιστευτικότητας «Το περιεχόμενο αυτού του μηνύματος … στο μέλλον.»).
- Όχι μακριές/μεσαίες παύλες στα email.
- Μήνυμα πελάτη παλαιότερο από 24 ώρες: «Συγγνώμη για την καθυστέρηση στην απάντηση.»
- Σημειώσεις παραγγελιών: πρόσθεση πριν/μετά, ποτέ αντικατάσταση.
- Τα πρόχειρα [CONFIG] και το aftersales.env δεν ανεβαίνουν ποτέ στο GitHub.
- Προτιμήσεις Σπήλιου: προτάσεις μόνο με βάση πραγματικά δεδομένα, όχι υποθέσεις. Καμία απόφαση που ρισκάρει το κέρδος. Αν κάτι δεν είναι βέβαιο, το λες.

## 5. Τρέχουσα κατάσταση (02/12)
- Αντικαταβολή: Shopify Flow προσθέτει «Χρέωση Αντικαταβολής» (variant 52516844601671) = 3,00€ μετά την παραγγελία και στέλνει email «Η παραγγελία σας #N επιβεβαιώθηκε 🏁» με το τελικό ποσό. Επιβεβαιώθηκε σε #1728 και στη δοκιμαστική #1729. Σε κάθε ADDRESSHUNTER: έλεγχος ότι οι νέες COD παραγγελίες έχουν τη χρέωση 3€.
- Παραλαβή από το κατάστημα: αφαιρέθηκε (General profile 127043371335, zone Domestic 626196152647). Μένουν Γενική 3,30€ έως 34,99€ / δωρεάν 35 έως 300€ και Box Now.
- Theme: `locales/el.json` γραμμές 470/478/486 «Αντικαταβολή (+3€)» έτοιμο, ΔΕΝ έχει δημοσιευτεί (θέλει «ναι»). Live theme gid://shopify/OnlineStoreTheme/185526747463.
- Meta act_43924057: όριο 3000€, διαφημίσεις ενεργές.
- Επιστροφές 34% (κατάστημα 45,5%, πόρτα 19,1%). Ανεξόφλητες αντικαταβολές 1.050,42€ (43 vouchers, 755,86€ πάνω από 7 ημέρες).

## 6. Εκκρεμότητες
- 91 email «γιατί δεν παραλάβατε» (60 ημέρες, μόνο ερώτηση): ΔΕΝ στάλθηκαν, θέλουν επιβεβαίωση.
- #1593 διόρθωση διεύθυνσης (Μεγάλου Αλεξάνδρου 03, Αρκαλοχώρι 70300) + απάντηση (msg 1a2121a114264200).
- #1638 υπενθύμιση (thread 1a1de20d437b97de). #1643 σημείωση κατά Σπήλιο. #1723 απόφαση (πυροσβεστήρας). #1664 απόφαση.
- Για τον Σπήλιο χειροκίνητα: ακύρωση δοκιμαστικής #1729, διόρθωση πολιτικής αποστολής (Γενική 3,30€ έως 34,99€, δωρεάν από 35€, BOX NOW όπως στο checkout, αντικαταβολή +3€), απόφαση 29€ ή 35€ για δωρεάν μεταφορικά (το site γράφει 29€, το checkout 35€), αντικατάσταση νομικού κειμένου (αντιγραμμένο από άλλη εταιρεία), πληρωμή Google Workspace, έλεγχος ειδοποίησης σύνδεσης iPad.
