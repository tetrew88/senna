"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessLifeCycleErrors.failedCloneSennaProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneSennaProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneSennaProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneSennaProcess
    target = SennaProcessTarget()
