"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessAccessErrors.failedInspectExternalProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectExternalProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectExternalProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectExternalProcess
    target = ExternalProcessTarget()
