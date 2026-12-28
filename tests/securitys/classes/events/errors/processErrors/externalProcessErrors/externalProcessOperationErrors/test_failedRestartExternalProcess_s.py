"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.failedRestartExternalProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRestartExternalProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRestartExternalProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRestartExternalProcess
    target = ExternalProcessTarget()
