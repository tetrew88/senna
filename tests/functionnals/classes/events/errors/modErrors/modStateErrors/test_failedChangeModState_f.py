"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.failedChangeModState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeModState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeModState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeModState
    target = ModTarget()
