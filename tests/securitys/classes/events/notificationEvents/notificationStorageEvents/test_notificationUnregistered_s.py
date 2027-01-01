"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStorageEvents.notificationUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationUnregistered
    target = NotificationTarget()
