"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationTagsEvents.notificationTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationTagAdded
    target = NotificationTarget()
