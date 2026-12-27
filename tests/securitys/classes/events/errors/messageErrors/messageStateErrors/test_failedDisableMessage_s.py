"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.failedDisableMessage import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableMessage_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableMessage

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableMessage
    target = MessageTarget()
