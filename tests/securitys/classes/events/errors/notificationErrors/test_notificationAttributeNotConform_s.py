"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationAttributeNotConform
    target = NotificationTarget()
