"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStorageEvents.notificationStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationStorageEvent
    target = NotificationTarget()
