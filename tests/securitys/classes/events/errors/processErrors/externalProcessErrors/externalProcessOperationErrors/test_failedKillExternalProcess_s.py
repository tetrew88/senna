"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.failedKillExternalProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedKillExternalProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedKillExternalProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedKillExternalProcess
    target = ExternalProcessTarget()
