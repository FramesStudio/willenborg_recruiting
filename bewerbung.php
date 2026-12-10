<?php
/**
 * Maler Willenborg · Schnellbewerbung
 * Nimmt die Bewerbung aus dem Formular entgegen und schickt sie per E-Mail an Beate Lamping.
 * Es wird nichts auf dem Server gespeichert.
 *
 * Mit JavaScript schickt die Seite JSON und bekommt JSON zurück.
 * Ohne JavaScript kommt ein normales Formular, danach geht es weiter auf danke.html.
 *
 * Läuft auf jedem Webspace mit PHP 7.4 oder neuer (z. B. STRATO).
 */
declare(strict_types=1);
ini_set('display_errors', '0');   // Warnungen nie in die Antwort schreiben (JSON muss sauber bleiben)

/* ---------- Einstellungen ---------- */
const EMPFAENGER    = 'beate-maler.willenborg@gmx.de';
const ABSENDER_NAME = 'Jobseite Maler Willenborg';
// Absender muss eine Adresse der eigenen Domain sein, sonst landen Mails im Spam oder werden abgelehnt.
// Bei STRATO vorhandenes Postfach der Domain (Rückläufer landen dort). Leer lassen = „bewerbung@<eigene-domain>“.
const ABSENDER      = 'webmaster@jobs-willenborg.de';   // bei SMTP: dieselbe Adresse wie SMTP_USER
// Versand über den STRATO-Mailserver mit Anmeldung (besser gegen Spam-Einstufung als PHP mail()).
// Die Zugangsdaten stehen NICHT hier, sondern in zugangsdaten.php (Vorlage: zugangsdaten.beispiel.php).
// Fehlt die Datei, wird mit PHP mail() verschickt. Klappt SMTP einmal nicht, ebenfalls.
const SMTP_HOST     = 'smtp.strato.de';
const SMTP_PORT     = 465;
const DANKE_SEITE   = 'danke.html';
const MIN_DAUER_MS  = 1200;   // schneller füllt kein Mensch das Formular aus (nur bei JavaScript gemessen)
const MAX_BYTES     = 8192;

date_default_timezone_set('Europe/Berlin');
header('X-Content-Type-Options: nosniff');
header('Cache-Control: no-store');

$istJson = stripos($_SERVER['CONTENT_TYPE'] ?? '', 'application/json') !== false;

/* ---------- Antworten ---------- */
function fertig(bool $istJson): void
{
    if ($istJson) {
        header('Content-Type: application/json; charset=utf-8');
        echo '{"ok":true}';
    } else {
        header('Location: ' . DANKE_SEITE, true, 303);
    }
    exit;
}

function fehler(bool $istJson, int $code, string $text): void
{
    http_response_code($code);
    if ($istJson) {
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode(['ok' => false, 'fehler' => $text], JSON_UNESCAPED_UNICODE);
        exit;
    }
    header('Content-Type: text/html; charset=utf-8');
    $t = htmlspecialchars($text, ENT_QUOTES, 'UTF-8');
    echo '<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
       . '<title>Bewerbung · Maler Willenborg</title><meta name="robots" content="noindex"><link rel="stylesheet" href="styles.css"></head>'
       . '<body><main class="legal"><div class="wrap"><h1>Das hat leider nicht geklappt.</h1><p>' . $t . '</p>'
       . '<p><a href="index.html#bewerben">Zurück zur Bewerbung</a> oder ruf uns an: <a href="tel:+494443514472">04443 514472</a></p>'
       . '</div></main></body></html>';
    exit;
}

/* ---------- Anfrage prüfen ---------- */
if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    header('Allow: POST');
    fehler($istJson, 405, 'Bitte nutze das Formular auf der Stellenseite.');
}
if ((int)($_SERVER['CONTENT_LENGTH'] ?? 0) > MAX_BYTES) {
    fehler($istJson, 413, 'Die Anfrage ist zu groß.');
}

// Eigene Domain (ohne www, nur erlaubte Zeichen)
$host = strtolower((string)($_SERVER['HTTP_HOST'] ?? 'localhost'));
$host = preg_replace('/:\d+$/', '', $host);
$host = preg_replace('/[^a-z0-9.\-]/', '', $host);
$domain = preg_replace('/^www\./', '', $host);

// Anfragen von fremden Seiten ablehnen (der Browser schickt „Origin“ mit)
$origin = (string)($_SERVER['HTTP_ORIGIN'] ?? '');
if ($origin !== '') {
    $oh = strtolower((string)parse_url($origin, PHP_URL_HOST));
    if (preg_replace('/^www\./', '', $oh) !== $domain) {
        fehler($istJson, 403, 'Diese Anfrage ist nicht erlaubt.');
    }
}

if ($istJson) {
    $roh = (string)file_get_contents('php://input', false, null, 0, MAX_BYTES + 1);
    $in = json_decode($roh, true);
    if (!is_array($in)) {
        fehler($istJson, 400, 'Die Angaben konnten nicht gelesen werden.');
    }
} else {
    $in = $_POST;
}

function feld(array $in, string $k, int $max): string
{
    $v = isset($in[$k]) && is_scalar($in[$k]) ? (string)$in[$k] : '';
    if (!mb_check_encoding($v, 'UTF-8')) {
        return '';
    }
    $v = preg_replace('/[\x00-\x1F\x7F]+/u', ' ', $v); // keine Zeilenumbrüche oder Steuerzeichen
    $v = trim((string)preg_replace('/\s+/u', ' ', (string)$v));
    return mb_substr($v, 0, $max);
}

// Spam-Falle: Dieses Feld ist für Menschen unsichtbar. Ist es ausgefüllt, tun wir so, als hätte es geklappt.
if (feld($in, 'website', 200) !== '') {
    fertig($istJson);
}
$dauer = isset($in['dauer_ms']) && is_numeric($in['dauer_ms']) ? (int)$in['dauer_ms'] : null;
if ($istJson && $dauer !== null && $dauer > 0 && $dauer < MIN_DAUER_MS) {
    fertig($istJson);
}

/* ---------- Felder ---------- */
$jobs = [
    'maler'        => 'Maler und Lackierer (m/w/d)',
    'helfer'       => 'Erfahrener Malerhelfer (m/w/d)',
    'quereinstieg' => 'Quereinstieg (m/w/d)',
    'ausbildung'   => 'Ausbildung zum Maler und Lackierer (m/w/d)',
];
$erfahrungen = [
    'keine'   => 'Noch keine',
    'unter-2' => 'Unter 2 Jahre',
    '2-5'     => '2 bis 5 Jahre',
    'ueber-5' => 'Über 5 Jahre',
];
$formulare = [
    'hero'    => 'Formular oben auf der Seite',
    'fenster' => 'Bewerbungsfenster',
];

$job       = $jobs[feld($in, 'job', 40)] ?? '';
$erfahrung = $erfahrungen[feld($in, 'erfahrung', 40)] ?? '';
$vorname   = feld($in, 'vorname', 60);
$telefon   = feld($in, 'telefon', 40);
$ziffern   = preg_replace('/\D/', '', $telefon);
$wa        = $in['whatsapp'] ?? false;
$whatsapp  = $wa === true || $wa === 'ja' || $wa === 'true' || $wa === 1 || $wa === '1';
$formular  = $formulare[feld($in, 'formular', 20)] ?? 'Formular ohne JavaScript';

if ($job === '' || $erfahrung === '') {
    fehler($istJson, 422, 'Bitte wähle deine Stelle und deine Berufserfahrung aus.');
}
if (mb_strlen($vorname) < 2) {
    fehler($istJson, 422, 'Bitte gib deinen Vornamen ein.');
}
if (!preg_match('/^[0-9 +()\/.\-]+$/', $telefon) || strlen($ziffern) < 6 || strlen($ziffern) > 20) {
    fehler($istJson, 422, 'Bitte gib eine Handynummer ein, unter der wir dich erreichen.');
}

// Nummer international für WhatsApp und Anruf (deutsche Nummern ohne Vorwahl +49 ergänzen)
if (strpos($telefon, '+') === 0) {
    $intl = $ziffern;
} elseif (strpos($ziffern, '00') === 0) {
    $intl = substr($ziffern, 2);
} elseif (strpos($ziffern, '0') === 0) {
    $intl = '49' . substr($ziffern, 1);
} else {
    $intl = $ziffern;
}

/* ---------- E-Mail ---------- */
$zeit = date('d.m.Y') . ' um ' . date('H:i') . ' Uhr';
$dauerText = ($dauer !== null && $dauer > 0) ? ' (ausgefüllt in ' . str_replace('.', ',', sprintf('%.1f', $dauer / 1000)) . ' Sekunden)' : '';

$zeilen = [
    'Hallo Beate,',
    '',
    'über die Jobseite ist eine neue Bewerbung reingekommen.',
    '',
    'Vorname:       ' . $vorname,
    'Handynummer:   ' . $telefon,
    'Kontakt:       ' . ($whatsapp ? 'Lieber per WhatsApp' : 'Anruf oder SMS'),
    'Interesse an:  ' . $job,
    'Erfahrung:     ' . $erfahrung,
    '',
    'Direkt melden:',
    'WhatsApp:  https://wa.me/' . $intl,
    'Anrufen:   +' . $intl,
    '',
    'Auf der Seite steht: Wir melden uns persönlich bei dir.',
    '',
    '-- ',
    'Eingegangen am ' . $zeit . ' über: ' . $formular . $dauerText . '.',
];
$text = implode("\r\n", $zeilen) . "\r\n";

// SMTP-Zugang aus zugangsdaten.php (liegt nur auf dem Server, nie im Repo)
$smtp = ['user' => '', 'pass' => ''];
if (is_file(__DIR__ . '/zugangsdaten.php')) {
    $z = include __DIR__ . '/zugangsdaten.php';
    if (is_array($z)) {
        $smtp['user'] = (string)($z['smtp_benutzer'] ?? '');
        $smtp['pass'] = (string)($z['smtp_passwort'] ?? '');
    }
}

$absender = ABSENDER !== '' ? ABSENDER : ($smtp['user'] !== '' ? $smtp['user'] : 'bewerbung@' . $domain);
$betreff  = 'Neue Bewerbung: ' . $vorname . ' (' . $job . ')';
$betreffKodiert = '=?UTF-8?B?' . base64_encode($betreff) . '?=';
$nameKodiert    = '=?UTF-8?B?' . base64_encode(ABSENDER_NAME) . '?=';

$kopf = [
    'From'                      => $nameKodiert . ' <' . $absender . '>',
    'Date'                      => date('r'),
    'Message-ID'                => '<' . date('YmdHis') . '.' . bin2hex(random_bytes(8)) . '@' . ($domain !== '' ? $domain : 'localhost') . '>',
    'MIME-Version'              => '1.0',
    'Content-Type'              => 'text/plain; charset=UTF-8',
    'Content-Transfer-Encoding' => '8bit',
    'X-Mailer'                  => 'Jobseite Maler Willenborg',
];

/** Versand per SMTP mit Anmeldung (SSL), ohne Zusatzbibliothek. */
function smtp_senden(string $benutzer, string $passwort, string $von, string $an, string $betreff, string $text, array $kopf, string $helo): bool
{
    $s = @stream_socket_client('ssl://' . SMTP_HOST . ':' . SMTP_PORT, $nr, $err, 15);
    if (!$s) {
        return false;
    }
    stream_set_timeout($s, 15);
    $lesen = function () use ($s): string {
        $antwort = '';
        while (($zeile = fgets($s, 1024)) !== false) {
            $antwort .= $zeile;
            if (strlen($zeile) < 4 || $zeile[3] === ' ') {
                break;
            }
        }
        return $antwort;
    };
    $befehl = function (string $cmd, array $erwartet) use ($s, $lesen): bool {
        if ($cmd !== '') {
            fwrite($s, $cmd . "\r\n");
        }
        return in_array((int)substr($lesen(), 0, 3), $erwartet, true);
    };
    $daten = '';
    foreach ($kopf as $k => $v) {
        $daten .= $k . ': ' . $v . "\r\n";
    }
    $daten .= 'To: ' . $an . "\r\n" . 'Subject: ' . $betreff . "\r\n\r\n";
    $daten .= preg_replace('/^\./m', '..', $text); // Punkt am Zeilenanfang verdoppeln (SMTP-Regel)
    $ok = $befehl('', [220])
        && $befehl('EHLO ' . $helo, [250])
        && $befehl('AUTH LOGIN', [334])
        && $befehl(base64_encode($benutzer), [334])
        && $befehl(base64_encode($passwort), [235])
        && $befehl('MAIL FROM:<' . $von . '>', [250])
        && $befehl('RCPT TO:<' . $an . '>', [250, 251])
        && $befehl('DATA', [354])
        && $befehl($daten . "\r\n.", [250]);
    @fwrite($s, "QUIT\r\n");
    fclose($s);
    return $ok;
}

$ok = false;
if ($smtp['user'] !== '' && $smtp['pass'] !== '') {
    $ok = smtp_senden($smtp['user'], $smtp['pass'], $absender, EMPFAENGER, $betreffKodiert, $text, $kopf, $domain !== '' ? $domain : 'localhost');
    if (!$ok) {
        error_log('Bewerbung: SMTP-Versand fehlgeschlagen, versuche PHP mail()');
    }
}
if (!$ok) {
    $ok = mail(EMPFAENGER, $betreffKodiert, $text, $kopf, '-f' . $absender);
}
if (!$ok) {
    fehler($istJson, 500, 'Deine Bewerbung konnte gerade nicht verschickt werden. Bitte versuch es noch einmal.');
}
fertig($istJson);
