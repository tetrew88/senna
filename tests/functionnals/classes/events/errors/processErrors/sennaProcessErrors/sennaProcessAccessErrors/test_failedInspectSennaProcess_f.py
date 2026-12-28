"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessAccessErrors.failedInspectSennaProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectSennaProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectSennaProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectSennaProcess
    target = SennaProcessTarget()
