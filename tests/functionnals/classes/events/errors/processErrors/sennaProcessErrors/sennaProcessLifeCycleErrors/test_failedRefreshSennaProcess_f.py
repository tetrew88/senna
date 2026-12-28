"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessLifeCycleErrors.failedRefreshSennaProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRefreshSennaProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRefreshSennaProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRefreshSennaProcess
    target = SennaProcessTarget()
