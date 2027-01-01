"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationOperationErrors.notificationNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationNotFound
    target = NotificationTarget()
