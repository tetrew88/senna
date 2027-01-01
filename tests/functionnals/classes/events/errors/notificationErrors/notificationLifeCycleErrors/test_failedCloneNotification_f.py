"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationLifeCycleErrors.failedCloneNotification import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneNotification_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneNotification

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneNotification
    target = NotificationTarget()
