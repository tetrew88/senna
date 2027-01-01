"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.failedCheckNotificationConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckNotificationConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckNotificationConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckNotificationConformity
    target = NotificationTarget()
