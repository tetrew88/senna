"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.failedDisableNotification import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableNotification_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableNotification

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableNotification
    target = NotificationTarget()
