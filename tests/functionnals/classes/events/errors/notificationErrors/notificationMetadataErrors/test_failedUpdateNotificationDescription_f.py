"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationMetadataErrors.failedUpdateNotificationDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNotificationDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNotificationDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNotificationDescription
    target = NotificationTarget()
