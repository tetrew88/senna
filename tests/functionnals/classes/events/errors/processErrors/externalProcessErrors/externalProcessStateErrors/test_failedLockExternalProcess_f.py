"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.failedLockExternalProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockExternalProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockExternalProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockExternalProcess
    target = ExternalProcessTarget()
