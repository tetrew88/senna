"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.failedUnlockNotification import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockNotification_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockNotification

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockNotification
    target = NotificationTarget()
