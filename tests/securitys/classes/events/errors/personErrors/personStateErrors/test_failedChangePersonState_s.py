"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.failedChangePersonState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangePersonState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangePersonState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangePersonState
    target = PersonTarget()
