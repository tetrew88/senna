"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.notificationStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationStateError
    target = NotificationTarget()
