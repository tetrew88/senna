"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.failedChangeExternalProcessState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeExternalProcessState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeExternalProcessState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeExternalProcessState
    target = ExternalProcessTarget()
