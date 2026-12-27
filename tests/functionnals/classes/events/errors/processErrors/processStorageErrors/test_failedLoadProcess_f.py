"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStorageErrors.failedLoadProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadProcess
    target = ProcessTarget()
