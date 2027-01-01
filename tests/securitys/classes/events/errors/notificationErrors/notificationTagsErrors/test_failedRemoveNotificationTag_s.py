"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationTagsErrors.failedRemoveNotificationTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveNotificationTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveNotificationTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveNotificationTag
    target = NotificationTarget()
