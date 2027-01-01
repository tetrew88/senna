"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.failedLockNotification import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockNotification_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockNotification

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockNotification
    target = NotificationTarget()
