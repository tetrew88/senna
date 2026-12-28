"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.failedChangeSennaProcessState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeSennaProcessState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeSennaProcessState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeSennaProcessState
    target = SennaProcessTarget()
