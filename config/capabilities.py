# Appium 서버 URL 설정
appium_server_url = "http://0.0.0.0:4723/wd/hub"

# 터미널 맥스
capabilities = dict(
    platformName='Android',  # 테스트할 플랫폼을 지정 (예: Android)
    automationName='uiautomator2',  # 사용하고자 하는 자동화 엔진 지정 (예: uiautomator2)
    deviceName='2790001290',  # 테스트할 기기의 이름 또는 ID 지정
    appPackage='com.payhere.big',  # 실행할 앱의 패키지 이름 지정
    appActivity='com.payhere.big.activity.SplashActivity',
    instrumentApp='true',  # 계측 모드를 활성화하여 앱의 내부 테스트 기능 사용 가능
    dontStopAppOnReset=True,  # 앱 리셋 시 상태를 유지하도록 설정
    noReset=True,  # 앱을 처음부터 시작하지 않고 이전 상태를 유지하도록 설정
    autoGrantPermissions=True,
)

# # 셀러 - 태블릿
# capabilities = dict(
#      platformName='Android',  # 테스트할 플랫폼을 지정 (예: Android)
#      automationName='uiautomator2',  # 사용하고자 하는 자동화 엔진 지정 (예: uiautomator2)
#      deviceName='R9PT507HHXA',  # 테스트할 기기의 이름 또는 ID 지정
#      appPackage='com.payhere.cat',  # 실행할 앱의 패키지 이름 지정 / # com.payhere.dev (개발)
#      appActivity='in.payhere.MainActivity',  # 실행할 앱의 메인 액티비티 지정
#      instrumentApp='true',  # 계측 모드를 활성화하여 앱의 내부 테스트 기능 사용 가능
#      dontStopAppOnReset=True,  # 앱 리셋 시 상태를 유지하도록 설정
#      noReset=True,  # 앱을 처음부터 시작하지 않고 이전 상태를 유지하도록 설정
#      autoGrantPermissions=True  # 자동으로 필요한 권한을 허용하도록 설정
# )

# 터미널
# capabilities = dict(
#     platformName='Android',  # 테스트할 플랫폼을 지정 (예: Android)
#     automationName='uiautomator2',  # 사용하고자 하는 자동화 엔진 지정 (예: uiautomator2)
#     deviceName='2210104171',  # 테스트할 기기의 이름 또는 ID 지정
#     appPackage='com.payhere.cat',  # 실행할 앱의 패키지 이름 지정
#     appActivity='com.payhere.cat.activity.SplashActivity',
#     instrumentApp='true',  # 계측 모드를 활성화하여 앱의 내부 테스트 기능 사용 가능
#     dontStopAppOnReset=True,  # 앱 리셋 시 상태를 유지하도록 설정
#     noReset=True,  # 앱을 처음부터 시작하지 않고 이전 상태를 유지하도록 설정
#     autoGrantPermissions=True,
# )

# # 페이히어앱 - 휴대폰
# capabilities = dict(
#      platformName='Android',  # 테스트할 플랫폼을 지정 (예: Android)
#      automationName='uiautomator2',  # 사용하고자 하는 자동화 엔진 지정 (예: uiautomator2)
#      deviceName='R3CM810D0ZT',  # 테스트할 기기의 이름 또는 ID 지정
#      appPackage='com.payhereuntact.dev',  # 실행할 앱의 패키지 이름 지정
#      appActivity='com.payhereuntact.MainActivity',  # 실행할 앱의 메인 액티비티 지정
#      instrumentApp='true',  # 계측 모드를 활성화하여 앱의 내부 테스트 기능 사용 가능
#      dontStopAppOnReset=True,  # 앱 리셋 시 상태를 유지하도록 설정
#      noReset=True,  # 앱을 처음부터 시작하지 않고 이전 상태를 유지하도록 설정
#      autoGrantPermissions=True # 앱 실행 시 요구되는 권한 자동 승인
# )