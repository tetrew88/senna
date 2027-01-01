"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationOperationErrors.failedReadNotification import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedReadNotification_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedReadNotification

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedReadNotification
    target = NotificationTarget()
