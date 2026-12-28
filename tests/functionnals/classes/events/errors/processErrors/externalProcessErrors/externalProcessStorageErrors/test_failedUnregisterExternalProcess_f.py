"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStorageErrors.failedUnregisterExternalProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterExternalProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterExternalProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterExternalProcess
    target = ExternalProcessTarget()
