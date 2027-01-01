"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStorageEvents.notificationLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationLoaded
    target = NotificationTarget()
