"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationMetadataErrors.failedUpdateNotificationSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNotificationSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNotificationSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNotificationSourceName
    target = NotificationTarget()
