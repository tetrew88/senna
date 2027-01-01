"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationTagsEvents.notificationTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationTagAdded
    target = NotificationTarget()
