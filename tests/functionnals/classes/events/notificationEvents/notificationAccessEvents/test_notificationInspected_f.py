"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationAccessEvents.notificationInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationInspected
    target = NotificationTarget()
