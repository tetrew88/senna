"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStateEvents.notificationStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationStateEvent
    target = NotificationTarget()
