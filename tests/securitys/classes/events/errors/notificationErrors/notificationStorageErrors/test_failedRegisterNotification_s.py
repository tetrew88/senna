"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStorageErrors.failedRegisterNotification import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterNotification_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterNotification

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterNotification
    target = NotificationTarget()
