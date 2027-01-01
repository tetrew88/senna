"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.failedActivateNotification import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateNotification_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateNotification

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateNotification
    target = NotificationTarget()
