"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationAccessErrors.failedInspectNotification import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectNotification_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectNotification

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectNotification
    target = NotificationTarget()
