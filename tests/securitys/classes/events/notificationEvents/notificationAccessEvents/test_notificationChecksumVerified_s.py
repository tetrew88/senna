"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationAccessEvents.notificationChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationChecksumVerified
    target = NotificationTarget()
