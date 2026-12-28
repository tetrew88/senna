"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessLifeCycleErrors.failedCloneExternalProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneExternalProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneExternalProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneExternalProcess
    target = ExternalProcessTarget()
