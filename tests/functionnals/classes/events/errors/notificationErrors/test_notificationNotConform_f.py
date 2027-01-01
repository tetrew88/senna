"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationNotConform
    target = NotificationTarget()
