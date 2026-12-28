"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessLifeCycleErrors.failedUpdateSennaProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSennaProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSennaProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSennaProcess
    target = SennaProcessTarget()
