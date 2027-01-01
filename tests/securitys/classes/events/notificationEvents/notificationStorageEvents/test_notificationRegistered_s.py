"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStorageEvents.notificationRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationRegistered
    target = NotificationTarget()
