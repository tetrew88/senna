"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processLifeCycleErrors.failedInitializeProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeProcess
    target = ProcessTarget()
