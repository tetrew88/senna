"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processLifeCycleErrors.failedCloneProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneProcess
    target = ProcessTarget()
