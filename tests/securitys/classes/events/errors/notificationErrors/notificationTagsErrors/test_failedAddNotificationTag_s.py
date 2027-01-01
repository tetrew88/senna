"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationTagsErrors.failedAddNotificationTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddNotificationTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddNotificationTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddNotificationTag
    target = NotificationTarget()
