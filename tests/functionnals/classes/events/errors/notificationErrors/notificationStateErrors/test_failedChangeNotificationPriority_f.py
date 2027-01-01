"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.failedChangeNotificationPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeNotificationPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeNotificationPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeNotificationPriority
    target = NotificationTarget()
