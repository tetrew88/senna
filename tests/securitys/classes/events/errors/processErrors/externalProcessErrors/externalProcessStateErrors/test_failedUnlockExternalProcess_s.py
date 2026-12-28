"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.failedUnlockExternalProcess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockExternalProcess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockExternalProcess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockExternalProcess
    target = ExternalProcessTarget()
