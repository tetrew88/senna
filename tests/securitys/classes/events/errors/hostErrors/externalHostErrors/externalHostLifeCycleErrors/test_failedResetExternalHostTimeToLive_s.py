"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostLifeCycleErrors.failedResetExternalHostTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetExternalHostTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetExternalHostTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetExternalHostTimeToLive
    target = ExternalHostTarget()
