"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationTagsEvents.notificationTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationTagsEvent
    target = NotificationTarget()
