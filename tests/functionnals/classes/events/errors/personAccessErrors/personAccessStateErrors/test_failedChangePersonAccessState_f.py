"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.failedChangePersonAccessState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangePersonAccessState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangePersonAccessState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangePersonAccessState
    target = PersonAccessTarget()
