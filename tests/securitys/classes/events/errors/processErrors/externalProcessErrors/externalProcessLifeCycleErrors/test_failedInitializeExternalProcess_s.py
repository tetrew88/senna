"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessLifeCycleErrors.failedInitializeExternalProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeExternalProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeExternalProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeExternalProcess
    target = ExternalProcessTarget()
