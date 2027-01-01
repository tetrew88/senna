"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationError
    target = NotificationTarget()
