"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.failedChangeNotificationPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeNotificationPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeNotificationPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeNotificationPriority
    target = NotificationTarget()
