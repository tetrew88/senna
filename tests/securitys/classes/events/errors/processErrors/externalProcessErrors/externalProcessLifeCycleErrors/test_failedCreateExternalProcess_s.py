"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessLifeCycleErrors.failedCreateExternalProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateExternalProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateExternalProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateExternalProcess
    target = ExternalProcessTarget()
