"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.notificationInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationInactiveError
    target = NotificationTarget()
