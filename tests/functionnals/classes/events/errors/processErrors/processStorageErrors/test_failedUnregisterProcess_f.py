"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStorageErrors.failedUnregisterProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterProcess
    target = ProcessTarget()
