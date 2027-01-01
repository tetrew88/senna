"""extra import"""
import unittest

"""core imports"""
from classes.events.notificationEvents.notificationAccessEvents.notificationChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationChecksumVerified
    target = NotificationTarget()
