"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.failedChangeNotificationState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeNotificationState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeNotificationState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeNotificationState
    target = NotificationTarget()
