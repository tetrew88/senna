"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.failedUnlockNotification import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockNotification_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockNotification

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockNotification
    target = NotificationTarget()
