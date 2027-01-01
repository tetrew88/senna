"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStorageErrors.failedUnregisterNotification import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterNotification_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterNotification

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterNotification
    target = NotificationTarget()
