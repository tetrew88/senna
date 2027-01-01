"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationTagsErrors.failedUpdateNotificationTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNotificationTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNotificationTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNotificationTags
    target = NotificationTarget()
