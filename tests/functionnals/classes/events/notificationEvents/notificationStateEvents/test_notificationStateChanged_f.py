"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStateEvents.notificationStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationStateChanged
    target = NotificationTarget()
