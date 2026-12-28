"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.failedChangeModState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeModState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeModState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeModState
    target = ModTarget()
