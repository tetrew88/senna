"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processAccessErrors.failedInspectProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectProcess
    target = ProcessTarget()
