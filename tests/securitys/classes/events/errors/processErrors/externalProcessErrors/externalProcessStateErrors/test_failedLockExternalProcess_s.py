"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.failedLockExternalProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockExternalProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockExternalProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockExternalProcess
    target = ExternalProcessTarget()
