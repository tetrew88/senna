"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationEvent
    target = NotificationTarget()
