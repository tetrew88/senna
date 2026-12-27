"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.failedChangeExternalHostState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeExternalHostState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeExternalHostState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeExternalHostState
    target = ExternalHostTarget()
