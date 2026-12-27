"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageLifeCycleErrors.messageExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageExpiredError
    target = MessageTarget()
