"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationLifeCycleErrors.failedCreateNotification import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateNotification_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateNotification

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateNotification
    target = NotificationTarget()
