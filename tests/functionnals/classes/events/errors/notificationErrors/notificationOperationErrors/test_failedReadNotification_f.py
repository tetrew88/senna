"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationOperationErrors.failedReadNotification import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedReadNotification_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedReadNotification

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedReadNotification
    target = NotificationTarget()
