"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStorageEvents.notificationSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationSaved
    target = NotificationTarget()
