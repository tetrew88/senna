"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessLifeCycleErrors.failedCloneSennaProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneSennaProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneSennaProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneSennaProcess
    target = SennaProcessTarget()
