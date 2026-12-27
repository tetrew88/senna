"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedChangeSystemState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeSystemState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeSystemState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeSystemState
    target = SystemTarget()
