"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStorageErrors.failedSaveExternalProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveExternalProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveExternalProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveExternalProcess
    target = ExternalProcessTarget()
