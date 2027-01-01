"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStorageEvents.notificationUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationUnregistered
    target = NotificationTarget()
