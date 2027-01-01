"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.notificationErrors.notificationOperationErrors.notificationAlreadyExists import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationAlreadyExists_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationAlreadyExists

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationAlreadyExists
    target = NotificationTarget()
