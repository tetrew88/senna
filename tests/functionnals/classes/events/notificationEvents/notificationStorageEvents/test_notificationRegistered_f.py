"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStorageEvents.notificationRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationRegistered
    target = NotificationTarget()
