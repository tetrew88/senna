"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processLifeCycleErrors.failedUpdateProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProcess
    target = ProcessTarget()
