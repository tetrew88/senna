"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.failedChangeMessageState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeMessageState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeMessageState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeMessageState
    target = MessageTarget()
