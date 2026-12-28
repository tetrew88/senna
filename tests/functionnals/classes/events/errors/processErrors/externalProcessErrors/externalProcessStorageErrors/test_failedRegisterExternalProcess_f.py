"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStorageErrors.failedRegisterExternalProcess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterExternalProcess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterExternalProcess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterExternalProcess
    target = ExternalProcessTarget()
