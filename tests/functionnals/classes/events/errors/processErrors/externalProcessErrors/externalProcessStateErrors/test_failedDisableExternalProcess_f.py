"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.failedDisableExternalProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableExternalProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableExternalProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableExternalProcess
    target = ExternalProcessTarget()
