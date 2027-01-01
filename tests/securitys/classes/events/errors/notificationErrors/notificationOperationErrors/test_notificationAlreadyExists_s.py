"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationOperationErrors.notificationAlreadyExists import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationAlreadyExists_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationAlreadyExists

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationAlreadyExists
    target = NotificationTarget()
