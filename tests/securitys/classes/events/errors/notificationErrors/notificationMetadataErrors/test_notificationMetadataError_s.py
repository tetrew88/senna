"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationMetadataErrors.notificationMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationMetadataError
    target = NotificationTarget()
