"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.failedChangeClassState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeClassState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeClassState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeClassState
    target = MainClassTarget()
