"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationMetadataErrors.notificationMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationMetadataError
    target = NotificationTarget()
