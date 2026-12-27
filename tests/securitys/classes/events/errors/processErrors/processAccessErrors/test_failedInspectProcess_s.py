"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processAccessErrors.failedInspectProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectProcess
    target = ProcessTarget()
