"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessLifeCycleErrors.failedInitializeSennaProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeSennaProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeSennaProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeSennaProcess
    target = SennaProcessTarget()
