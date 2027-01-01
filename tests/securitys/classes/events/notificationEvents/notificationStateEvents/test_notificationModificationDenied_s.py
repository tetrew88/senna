"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStateEvents.notificationModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationModificationDenied
    target = NotificationTarget()
