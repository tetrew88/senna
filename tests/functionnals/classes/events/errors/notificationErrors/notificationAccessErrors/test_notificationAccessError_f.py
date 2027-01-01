"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationAccessErrors.notificationAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationAccessError
    target = NotificationTarget()
