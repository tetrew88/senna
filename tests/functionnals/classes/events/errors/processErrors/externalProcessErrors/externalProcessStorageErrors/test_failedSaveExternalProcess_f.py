"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStorageErrors.failedSaveExternalProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveExternalProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveExternalProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveExternalProcess
    target = ExternalProcessTarget()
