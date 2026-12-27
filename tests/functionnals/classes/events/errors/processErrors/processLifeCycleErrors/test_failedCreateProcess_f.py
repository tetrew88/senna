"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processLifeCycleErrors.failedCreateProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateProcess
    target = ProcessTarget()
