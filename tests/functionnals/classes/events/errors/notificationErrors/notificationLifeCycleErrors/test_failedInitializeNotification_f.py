"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationLifeCycleErrors.failedInitializeNotification import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeNotification_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeNotification

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeNotification
    target = NotificationTarget()
