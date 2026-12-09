<?php
/**
 * Pošiljanje e-pošte z obrazcev beezee.si.
 *
 * Pošta gre prek SMTP na istem strežniku (localhost:25), ne prek PHP mail().
 * Pri mail() (lokalna oddaja) Exim doda glavo »Sender: beezeesi@sh17.neoserv.si«,
 * ki jo Outlook pokaže kot »beezeesi@sh17.neoserv.si v imenu BEEZEE.SI«.
 * Če SMTP ne uspe, gre pošta po starem prek mail() (z -f), da se nič ne izgubi.
 */

function bz_send_mail(string $to, string $subject, string $body, string $headers, string $from): bool {
    if (bz_smtp_send($to, $subject, $body, $headers, $from)) {
        return true;
    }
    return @mail($to, $subject, $body, $headers, '-f' . $from);
}

function bz_smtp_send(string $to, string $subject, string $body, string $headers, string $from): bool {
    foreach ([$to, $from] as $addr) {
        if (!filter_var($addr, FILTER_VALIDATE_EMAIL)) { return false; }
    }
    $fp = @fsockopen('localhost', 25, $errno, $errstr, 10);
    if (!$fp) { return false; }
    stream_set_timeout($fp, 15);

    $read = function () use ($fp): string {
        $data = '';
        while (($line = fgets($fp, 515)) !== false) {
            $data .= $line;
            if (strlen($line) < 4 || $line[3] === ' ') { break; }
        }
        return $data;
    };
    $cmd = function (string $c, array $ok) use ($fp, $read): bool {
        fwrite($fp, $c . "\r\n");
        return in_array((int)substr($read(), 0, 3), $ok, true);
    };

    $domain = substr(strrchr($from, '@'), 1);
    $okFlow = in_array((int)substr($read(), 0, 3), [220], true)
        && $cmd('EHLO ' . $domain, [250])
        && $cmd('MAIL FROM:<' . $from . '>', [250])
        && $cmd('RCPT TO:<' . $to . '>', [250, 251])
        && $cmd('DATA', [354]);

    if ($okFlow) {
        $h = preg_replace("/\r?\n/", "\r\n", trim($headers));
        $msg = 'Date: ' . date('r') . "\r\n"
             . 'Message-ID: <' . bin2hex(random_bytes(12)) . '@' . $domain . ">\r\n"
             . 'To: ' . $to . "\r\n"
             . 'Subject: ' . $subject . "\r\n"
             . $h . "\r\n\r\n"
             . preg_replace("/\r?\n/", "\r\n", $body);
        $msg = preg_replace('/^\./m', '..', $msg); // dot-stuffing
        $okFlow = $cmd($msg . "\r\n.", [250]);
    }
    fwrite($fp, "QUIT\r\n");
    fclose($fp);
    return $okFlow;
}
