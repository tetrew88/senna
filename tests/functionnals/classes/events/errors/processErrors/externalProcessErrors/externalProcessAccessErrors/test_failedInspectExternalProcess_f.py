"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessAccessErrors.failedInspectExternalProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectExternalProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectExternalProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectExternalProcess
    target = ExternalProcessTarget()
