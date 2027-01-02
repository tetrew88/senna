"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.failedChangePersonAccessState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangePersonAccessState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangePersonAccessState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangePersonAccessState
    target = PersonAccessTarget()
