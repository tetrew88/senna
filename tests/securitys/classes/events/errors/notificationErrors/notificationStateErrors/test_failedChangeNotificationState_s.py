"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.failedChangeNotificationState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeNotificationState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeNotificationState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeNotificationState
    target = NotificationTarget()
