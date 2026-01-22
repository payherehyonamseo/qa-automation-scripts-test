from notifications.slack_notification import send_slack_notification

# 테스트 완료 후 Slack에 알림 전송
message = "Allure 테스트 리포트가 준비되었습니다. 확인하세요."
send_slack_notification(message)