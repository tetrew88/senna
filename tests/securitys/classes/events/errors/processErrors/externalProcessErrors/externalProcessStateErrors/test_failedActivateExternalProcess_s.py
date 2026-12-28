"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.failedActivateExternalProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateExternalProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateExternalProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateExternalProcess
    target = ExternalProcessTarget()
