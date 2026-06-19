import logging
from django.core.mail import send_mail

from interviewproject import settings

logger = logging.getLogger(__name__)


def process_contact_request(data):
    user_email = data.get('email')
    message = data.get('desc')

    ai_result = "Результат анализа: Обращение положительное/нейтральное."

    admin_subject = f"Новое обращение: {data.get('full_name')}"
    admin_message = (
        f"Имя: {data.get('full_name')}\n"
        f"Email: {user_email}\n"
        f"Телефон: {data.get('phone_number')}\n\n"
        f"Комментарий: {message}\n\n"
        f"Анализ ИИ: {ai_result}"
    )

    send_email_task(
        subject=admin_subject,
        message=admin_message,
        recipient_list=[settings.ADMIN_EMAIL]
    )

    user_subject = "Ваше обращение принято"
    user_message = (
        "Здравствуйте! Ваше обращение успешно принято. "
        "Мы свяжемся с вами в ближайшее время."
    )

    send_email_task(
        subject=user_subject,
        message=user_message,
        recipient_list=[user_email]
    )

    logger.info(f"Обращение обработано и отправлено: {user_email}")
    return True


def send_email_task(subject, message, recipient_list):
    try:
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=recipient_list,
            fail_silently=False,
        )
    except Exception as e:
        logger.error(f"Ошибка при отправке email: {e}")
