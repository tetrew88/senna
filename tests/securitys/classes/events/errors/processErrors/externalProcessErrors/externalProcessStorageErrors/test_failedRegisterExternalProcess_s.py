"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStorageErrors.failedRegisterExternalProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterExternalProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterExternalProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterExternalProcess
    target = ExternalProcessTarget()
