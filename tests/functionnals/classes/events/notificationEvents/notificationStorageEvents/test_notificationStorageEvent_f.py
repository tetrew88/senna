"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStorageEvents.notificationStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationStorageEvent
    target = NotificationTarget()
