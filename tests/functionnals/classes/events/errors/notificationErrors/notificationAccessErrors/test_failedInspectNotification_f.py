"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationAccessErrors.failedInspectNotification import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectNotification_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectNotification

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectNotification
    target = NotificationTarget()
