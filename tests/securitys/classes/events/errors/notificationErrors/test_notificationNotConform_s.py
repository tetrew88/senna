"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationNotConform
    target = NotificationTarget()
