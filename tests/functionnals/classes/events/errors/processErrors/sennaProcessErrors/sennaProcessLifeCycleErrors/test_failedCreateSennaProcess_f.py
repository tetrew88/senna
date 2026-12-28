"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessLifeCycleErrors.failedCreateSennaProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateSennaProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateSennaProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateSennaProcess
    target = SennaProcessTarget()
