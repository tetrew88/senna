"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationOperationErrors.failedSendNotification import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSendNotification_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSendNotification

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSendNotification
    target = NotificationTarget()
