"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationOperationErrors.failedSendNotification import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSendNotification_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSendNotification

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSendNotification
    target = NotificationTarget()
