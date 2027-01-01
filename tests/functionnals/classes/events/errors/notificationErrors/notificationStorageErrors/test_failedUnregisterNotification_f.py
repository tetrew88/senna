"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStorageErrors.failedUnregisterNotification import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterNotification_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterNotification

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterNotification
    target = NotificationTarget()
