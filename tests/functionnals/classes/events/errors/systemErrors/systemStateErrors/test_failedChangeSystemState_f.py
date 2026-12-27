"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedChangeSystemState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeSystemState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeSystemState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeSystemState
    target = SystemTarget()
