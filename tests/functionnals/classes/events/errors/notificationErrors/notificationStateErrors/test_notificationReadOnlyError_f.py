"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationStateErrors.notificationReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationReadOnlyError
    target = NotificationTarget()
