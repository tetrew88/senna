"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.failedActivateMessage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateMessage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateMessage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateMessage
    target = MessageTarget()
