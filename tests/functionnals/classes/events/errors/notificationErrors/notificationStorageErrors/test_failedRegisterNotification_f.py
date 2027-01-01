"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStorageErrors.failedRegisterNotification import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterNotification_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterNotification

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterNotification
    target = NotificationTarget()
