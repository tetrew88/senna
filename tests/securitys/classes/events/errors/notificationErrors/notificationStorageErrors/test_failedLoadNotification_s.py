"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStorageErrors.failedLoadNotification import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadNotification_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadNotification

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadNotification
    target = NotificationTarget()
