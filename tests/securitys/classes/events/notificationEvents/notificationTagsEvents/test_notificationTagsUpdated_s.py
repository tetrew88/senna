"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationTagsEvents.notificationTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationTagsUpdated
    target = NotificationTarget()
