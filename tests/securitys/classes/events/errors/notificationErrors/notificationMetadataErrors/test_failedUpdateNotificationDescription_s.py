"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationMetadataErrors.failedUpdateNotificationDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNotificationDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNotificationDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNotificationDescription
    target = NotificationTarget()
