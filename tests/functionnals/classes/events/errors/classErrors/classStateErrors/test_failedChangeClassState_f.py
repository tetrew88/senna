"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classStateErrors.failedChangeClassState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeClassState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeClassState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeClassState
    target = MainClassTarget()
