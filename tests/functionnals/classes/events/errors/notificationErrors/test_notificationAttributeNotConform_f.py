"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationAttributeNotConform
    target = NotificationTarget()
