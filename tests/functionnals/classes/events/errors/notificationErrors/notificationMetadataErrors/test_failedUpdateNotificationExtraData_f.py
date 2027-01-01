"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationMetadataErrors.failedUpdateNotificationExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNotificationExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNotificationExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNotificationExtraData
    target = NotificationTarget()
