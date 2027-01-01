"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.failedLockNotification import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockNotification_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockNotification

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockNotification
    target = NotificationTarget()
