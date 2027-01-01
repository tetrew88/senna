"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationStateEvents.notificationActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationActivated
    target = NotificationTarget()
