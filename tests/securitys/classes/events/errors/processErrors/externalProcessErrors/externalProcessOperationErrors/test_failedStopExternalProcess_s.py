"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.failedStopExternalProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStopExternalProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStopExternalProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStopExternalProcess
    target = ExternalProcessTarget()
