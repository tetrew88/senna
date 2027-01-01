"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationLifeCycleErrors.notificationExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationExpiredError
    target = NotificationTarget()
