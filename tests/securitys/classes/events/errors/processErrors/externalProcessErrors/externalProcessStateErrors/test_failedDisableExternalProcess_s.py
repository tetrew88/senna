"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.failedDisableExternalProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableExternalProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableExternalProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableExternalProcess
    target = ExternalProcessTarget()
