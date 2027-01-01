"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStorageErrors.failedSaveNotification import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveNotification_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveNotification

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveNotification
    target = NotificationTarget()
