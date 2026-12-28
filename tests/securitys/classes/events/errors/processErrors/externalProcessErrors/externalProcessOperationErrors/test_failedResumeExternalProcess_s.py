"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.failedResumeExternalProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResumeExternalProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResumeExternalProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResumeExternalProcess
    target = ExternalProcessTarget()
