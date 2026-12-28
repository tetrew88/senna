"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.failedActivateSennaProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateSennaProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateSennaProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateSennaProcess
    target = SennaProcessTarget()
