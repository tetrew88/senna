"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessLifeCycleErrors.failedRefreshExternalProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRefreshExternalProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRefreshExternalProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRefreshExternalProcess
    target = ExternalProcessTarget()
