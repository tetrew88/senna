"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStorageErrors.failedUnregisterExternalProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterExternalProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterExternalProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterExternalProcess
    target = ExternalProcessTarget()
