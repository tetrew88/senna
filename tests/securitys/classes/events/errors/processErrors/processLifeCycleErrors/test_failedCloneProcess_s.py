"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processLifeCycleErrors.failedCloneProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneProcess
    target = ProcessTarget()
