"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personStateErrors.failedChangePersonState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangePersonState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangePersonState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangePersonState
    target = PersonTarget()
