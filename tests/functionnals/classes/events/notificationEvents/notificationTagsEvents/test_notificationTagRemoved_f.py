"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationTagsEvents.notificationTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationTagRemoved
    target = NotificationTarget()
