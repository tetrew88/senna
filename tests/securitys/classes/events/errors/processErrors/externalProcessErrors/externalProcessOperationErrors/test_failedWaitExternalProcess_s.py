"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.failedWaitExternalProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedWaitExternalProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedWaitExternalProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedWaitExternalProcess
    target = ExternalProcessTarget()
