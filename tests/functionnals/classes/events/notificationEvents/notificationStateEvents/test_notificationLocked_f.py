"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStateEvents.notificationLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationLocked
    target = NotificationTarget()
