"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processLifeCycleErrors.failedInitializeProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeProcess
    target = ProcessTarget()
