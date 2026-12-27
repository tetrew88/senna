"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processLifeCycleErrors.failedUpdateProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProcess
    target = ProcessTarget()
