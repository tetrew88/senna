"""extra import"""
import unittest

"""core imports"""
from classes.tools.notificationTools.notificationTool import *
from tests.commons.commonClassTests_u import *

class Test_notificationTool_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the NotificationTool

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                create_notification
                get_class
                records
                class of a mod
                sort_notifications
    """

    coreClass = NotificationTool

    class ToolTestNotification(Notification):
        """
            notification of a mod
        """
        pass

    def setUp(self):
        self.instance = NotificationTool(id=1, readOnly=False)

    def test_creation(self):
        assert (self.instance.toolType, self.instance.toolName, self.instance.isConform) == ("notificationTool", "NotificationTool", True)

        with self.assertRaises(TypeError):
            NotificationTool(toolName=1)

    def test_create_notification(self):
        notification = NotificationTool.create_notification("title", "text", "good", "sender", 60)
        assert (notification.notificationTitle, notification.notificationText, notification.notificationLevel, notification.notificationSender, notification.timeToLive, notification.readOnly) == ("title", "text", "good", "sender", 60, False)
        assert NotificationTool.create_notification("title", level="bad") is NotificationTool.create_notification(1) is None

    def test_get_class(self):
        assert NotificationTool.get_class("Notification") is Notification
        assert NotificationTool.get_class("ToolTestNotification") is self.ToolTestNotification
        assert NotificationTool.get_class("MainClass") is None

    def test_records(self):
        for notification in (NotificationTool.create_notification("a"), self.ToolTestNotification(notificationTitle="b")):
            record = NotificationTool.get_notification_record(notification)
            rebuilt = NotificationTool.build_notification(record)
            assert (type(rebuilt) is type(notification), rebuilt == notification, rebuilt.uuid) == (True, True, notification.uuid)

        for damaged in (None, {}, {**record, "uuid": "other"}, {**record, "notificationClassesNames": ["Unknown"]}, {**record, "notificationData": {}}):
            assert NotificationTool.build_notification(damaged) is None

        assert NotificationTool.get_notification_record(1) == NotificationTool.get_notification_record(self.instance) == {}
        assert NotificationTool.get_notification_record(notification, {"bad": 1}) == {}
        notification._notificationTitle = 1
        assert NotificationTool.get_notification_record(notification) == {}

    def test_class_of_a_mod(self):
        class ToolTestBrokenNotification(Notification):
            @classmethod
            def __init_from_dict__(cls, data: dict):
                raise RuntimeError("error of the mod")

        # the mother takes the place of the class which fails, and nothing is lost at the next save
        record = NotificationTool.get_notification_record(ToolTestBrokenNotification(notificationTitle="a"))
        record["notificationData"]["picture"] = "cat.png"
        notification = NotificationTool.build_notification(record)
        assert type(notification) is Notification
        savedRecord = NotificationTool.get_notification_record(notification, record)
        assert (savedRecord["notificationClassesNames"], savedRecord["notificationData"]["picture"]) == (["ToolTestBrokenNotification", "Notification"], "cat.png")

    def test_sort_notifications(self):
        notifications = [NotificationTool.create_notification(title) for title in ("a", "b", "c")]

        # the clock of Windows can give the same date to two notifications
        for index, notification in enumerate(notifications):
            notification._instantiationDatetime = notification.instantiationDatetime.replace(year=2020 + index)

        assert NotificationTool.sort_notifications([notifications[1], None, notifications[0], notifications[2]]) == notifications[::-1]
        assert NotificationTool.sort_notifications(None) == []
