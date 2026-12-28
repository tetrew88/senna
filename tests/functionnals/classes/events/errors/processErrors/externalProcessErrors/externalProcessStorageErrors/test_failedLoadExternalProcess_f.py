"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStorageErrors.failedLoadExternalProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadExternalProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadExternalProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadExternalProcess
    target = ExternalProcessTarget()
