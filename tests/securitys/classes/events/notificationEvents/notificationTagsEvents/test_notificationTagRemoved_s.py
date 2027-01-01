"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationTagsEvents.notificationTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationTagRemoved
    target = NotificationTarget()
