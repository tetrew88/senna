"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStateEvents.notificationStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationStateEvent
    target = NotificationTarget()
