"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.failedChangeExternalProcessState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeExternalProcessState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeExternalProcessState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeExternalProcessState
    target = ExternalProcessTarget()
