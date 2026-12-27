"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.failedChangeExternalHostState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeExternalHostState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeExternalHostState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeExternalHostState
    target = ExternalHostTarget()
