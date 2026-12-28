"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.failedUnlockExternalProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockExternalProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockExternalProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockExternalProcess
    target = ExternalProcessTarget()
