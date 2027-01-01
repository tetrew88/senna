"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationMetadataErrors.failedUpdateNotificationSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNotificationSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNotificationSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNotificationSourceName
    target = NotificationTarget()
