"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStorageErrors.failedLoadExternalProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadExternalProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadExternalProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadExternalProcess
    target = ExternalProcessTarget()
