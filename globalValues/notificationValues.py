"""notification values"""
# maximum number of characters of the title, of the name of the sender, and of the text of a notification
MAX_NOTIFICATION_TITLE_LENGTH = 100
MAX_NOTIFICATION_TEXT_LENGTH = 500

# levels of a notification, from the quietest to the most important (good: good news, warning: to look at, error: a problem)
NOTIFICATION_LEVEL_INFORMATION = "information"
NOTIFICATION_LEVEL_GOOD = "good"
NOTIFICATION_LEVEL_WARNING = "warning"
NOTIFICATION_LEVEL_ERROR = "error"
NOTIFICATION_LEVELS = [NOTIFICATION_LEVEL_INFORMATION, NOTIFICATION_LEVEL_GOOD, NOTIFICATION_LEVEL_WARNING, NOTIFICATION_LEVEL_ERROR]

# maximum number of notifications kept: a new one takes the place of the oldest one
MAX_NOTIFICATIONS = 100

# name of the NotificationManager given to the scenarios, see add_program_manager of ScenarioManager
NOTIFICATION_MANAGER = "notificationManager"

# folder of the notifications in the folder .senna of the user: all the programs of this user share it
NOTIFICATIONS_FOLDER_NAME = "notifications"
NOTIFICATIONS_FILE_NAME = "notifications.sen"
NOTIFICATIONS_LOG_FILE_NAME = "notifications.log"

# reasons of the failure of the action which sends a notification, see ScenarioAction
SCENARIO_FAILURE_NO_NOTIFICATION_MANAGER = "noNotificationManager"
SCENARIO_FAILURE_NOTIFICATION_NOT_SENT = "notificationNotSent"
