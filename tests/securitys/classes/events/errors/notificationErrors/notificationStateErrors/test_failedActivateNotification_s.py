"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.failedActivateNotification import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateNotification_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateNotification

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateNotification
    target = NotificationTarget()
