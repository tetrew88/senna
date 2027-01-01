"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStateEvents.notificationPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationPriorityChanged
    target = NotificationTarget()
