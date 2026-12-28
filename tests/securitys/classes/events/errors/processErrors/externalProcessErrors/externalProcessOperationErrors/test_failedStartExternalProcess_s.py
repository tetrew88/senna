"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.failedStartExternalProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStartExternalProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStartExternalProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStartExternalProcess
    target = ExternalProcessTarget()
