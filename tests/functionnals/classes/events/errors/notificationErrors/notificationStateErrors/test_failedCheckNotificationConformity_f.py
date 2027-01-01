"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.failedCheckNotificationConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckNotificationConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckNotificationConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckNotificationConformity
    target = NotificationTarget()
