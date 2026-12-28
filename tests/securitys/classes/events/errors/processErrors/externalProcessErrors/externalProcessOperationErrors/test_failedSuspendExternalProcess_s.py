"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.failedSuspendExternalProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSuspendExternalProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSuspendExternalProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSuspendExternalProcess
    target = ExternalProcessTarget()
