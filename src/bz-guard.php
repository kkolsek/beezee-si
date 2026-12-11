<?php
/**
 * Zaščita obrazcev beezee.si pred spam roboti.
 *
 * main.js ob oddaji vsakega obrazca doda skriti polji:
 *   bz_js = "1"            – obrazec je oddal pravi brskalnik z JavaScriptom
 *   bz_el = sekunde        – koliko časa je bila stran odprta pred oddajo
 * Roboti, ki pošiljajo POST neposredno na .php, teh polj nimajo; tisti, ki
 * obrazec izpolnijo v delčku sekunde, imajo bz_el < 3.
 *
 * Zavrnjeni poskusi dobijo odgovor »uspeh« (robot ne izve, da je bil ujet),
 * e-pošta se ne pošlje, poskus se zapiše v beezee-panj/spam.log izven spletne mape.
 */

const BZ_MIN_SECONDS = 3;

/** Vrne razlog, če je oddaja videti kot robot, sicer null. */
function bz_bot_reason(): ?string {
    if (!empty($_POST['website'])) { return 'honeypot'; }
    if (($_POST['bz_js'] ?? '') !== '1') { return 'nojs'; }
    $el = $_POST['bz_el'] ?? '';
    if (!is_numeric($el) || (float)$el < BZ_MIN_SECONDS) { return 'fast'; }
    return null;
}

/** Zapiše ujet poskus (največ ~256 KB, nato se dnevnik začne znova). */
function bz_log_spam(string $form, string $reason, string $detail = ''): void {
    $config = file_exists(__DIR__ . '/config.php') ? require __DIR__ . '/config.php' : [];
    $dir = $config['panj_dir'] ?? dirname(__DIR__) . '/beezee-panj';
    if (!is_dir($dir)) { @mkdir($dir, 0750, true); }
    $file = $dir . '/spam.log';
    if (file_exists($file) && filesize($file) > 262144) { @rename($file, $file . '.old'); }
    $line = date('Y-m-d H:i:s') . "\t$form\t$reason\t" . ($_SERVER['REMOTE_ADDR'] ?? '') . "\t"
          . mb_substr(str_replace(["\r", "\n", "\t"], ' ', $detail), 0, 200) . "\n";
    @file_put_contents($file, $line, FILE_APPEND | LOCK_EX);
}
