"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostLifeCycleErrors.failedUpdateExternalHostTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateExternalHostTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateExternalHostTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateExternalHostTimeToLive
    target = ExternalHostTarget()
