"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStorageEvents.notificationSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationSaved
    target = NotificationTarget()
