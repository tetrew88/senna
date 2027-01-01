"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.notificationPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationPriorityError
    target = NotificationTarget()
