"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.failedChangeExternalHostPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeExternalHostPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeExternalHostPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeExternalHostPriority
    target = ExternalHostTarget()
