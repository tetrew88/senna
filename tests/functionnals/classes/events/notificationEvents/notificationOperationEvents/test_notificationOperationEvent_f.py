"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationOperationEvents.notificationOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationOperationEvent
    target = NotificationTarget()
