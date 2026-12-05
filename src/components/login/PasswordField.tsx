import { useTranslation } from 'react-i18next'
import { useState, type InputHTMLAttributes } from 'react';
import { Eye, EyeOff } from './eye-icons';

/** Password input with a show/hide toggle, styled like the other valley auth fields. */
export function PasswordField(props: Omit<InputHTMLAttributes<HTMLInputElement>, 'type'>) {
  const { t } = useTranslation()
  const [visible, setVisible] = useState(false);
  const label = visible ? t('ui.auth.hidePassword') : t('ui.auth.showPassword');
  // Not a wrapping <label>: a button inside it would be part of the input's accessible name.
  return (
    <div className="valley-field valley-password">
      <input {...props} type={visible ? 'text' : 'password'} aria-label={t('ui.auth.password')} autoCapitalize="none" spellCheck={false} />
      <button type="button" aria-label={label} title={label} aria-pressed={visible} onClick={() => setVisible(v => !v)}>
        {visible ? <EyeOff /> : <Eye />}
      </button>
    </div>
  );
}
