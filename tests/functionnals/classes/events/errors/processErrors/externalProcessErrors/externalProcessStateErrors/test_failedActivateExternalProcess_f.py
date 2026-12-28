"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.failedActivateExternalProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateExternalProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateExternalProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateExternalProcess
    target = ExternalProcessTarget()
