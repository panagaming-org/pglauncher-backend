import html


def build_verification_email_html(
    code: str,
    purpose: str = "verify",
    brand_name: str = "PanaGaming - Triana Launcher",
    expires_minutes: int = 10,
) -> str:
    safe_code = html.escape((code or "").strip())
    safe_brand = html.escape(brand_name.strip())

    is_reset = purpose in ("reset_password", "recover_password", "forgot_password", "reset")
    badge_text = "RECUPERACIÓN DE CONTRASEÑA" if is_reset else "VERIFICACIÓN DE CUENTA"
    heading_text = (
        "Restablece tu contraseña" if is_reset else "Verifica tu correo electrónico"
    )
    intro_text = (
        "Hemos recibido una solicitud para cambiar la contraseña de tu cuenta. "
        "Introduce el siguiente código de 6 dígitos para continuar:"
        if is_reset
        else "Gracias por registrarte. Introduce el siguiente código de 6 dígitos "
        "para activar tu cuenta y empezar a usar el launcher:"
    )

    return f"""\
        <!DOCTYPE html>
        <html lang="es">
        <head>
        <meta charset="UTF-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1.0" />
        <title>{heading_text} — {safe_brand}</title>
        </head>
        <body style="margin: 0; padding: 0; background-color: #0b1120; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Arial, sans-serif; color: #e2e8f0;">
        <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color: #0b1120; padding: 32px 16px;">
            <tr>
            <td align="center">
                <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width: 520px; background-color: #1e293b; border: 1px solid #334155; border-radius: 14px; overflow: hidden;">
                
                <!-- Franja superior -->
                <tr>
                    <td style="background: linear-gradient(90deg, #16a34a 0%, #22c55e 100%); height: 5px; font-size: 0; line-height: 0;">&nbsp;</td>
                </tr>

                <!-- Cabecera -->
                <tr>
                    <td style="padding: 28px 32px 8px 32px;">
                    <span style="display: inline-block; padding: 4px 10px; font-size: 11px; font-weight: 700; letter-spacing: 0.08em; color: #4ade80; background-color: rgba(34, 197, 94, 0.12); border: 1px solid rgba(74, 222, 128, 0.3); border-radius: 999px;">
                        {badge_text}
                    </span>
                    <h1 style="margin: 14px 0 8px 0; font-size: 24px; line-height: 1.3; font-weight: 700; color: #f8fafc;">
                        {heading_text}
                    </h1>
                    <p style="margin: 0; font-size: 15px; line-height: 1.6; color: #94a3b8;">
                        {intro_text}
                    </p>
                    </td>
                </tr>

                <!-- Caja del código -->
                <tr>
                    <td style="padding: 22px 32px;">
                    <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color: #0f172a; border: 1px solid #334155; border-radius: 10px;">
                        <tr>
                        <td align="center" style="padding: 20px 16px;">
                            <div style="font-size: 11px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.12em; color: #64748b; margin-bottom: 8px;">
                            Tu código de acceso
                            </div>
                            <div style="font-family: 'Courier New', Courier, monospace; font-size: 34px; font-weight: 800; letter-spacing: 10px; color: #22c55e; line-height: 1.2;">
                            {safe_code}
                            </div>
                        </td>
                        </tr>
                    </table>
                    </td>
                </tr>

                <!-- Aviso de caducidad y seguridad -->
                <tr>
                    <td style="padding: 0 32px 26px 32px;">
                    <p style="margin: 0 0 10px 0; font-size: 13px; line-height: 1.6; color: #cbd5e1;">
                        Este código caduca en <strong style="color: #f8fafc;">{expires_minutes} minutos</strong> y solo puede utilizarse una vez.
                    </p>
                    <p style="margin: 0; font-size: 12px; line-height: 1.6; color: #64748b;">
                        Si no has solicitado este código, puedes ignorar este mensaje de forma segura; tu cuenta no sufrirá cambios.
                    </p>
                    </td>
                </tr>

                <!-- Pie -->
                <tr>
                    <td style="padding: 16px 32px; background-color: #0f172a; border-top: 1px solid #334155; text-align: center;">
                    <p style="margin: 0; font-size: 12px; color: #64748b;">
                        Enviado automáticamente por <strong style="color: #94a3b8;">{safe_brand}</strong>
                    </p>
                    </td>
                </tr>

                </table>
            </td>
            </tr>
        </table>
        </body>
        </html>
    """