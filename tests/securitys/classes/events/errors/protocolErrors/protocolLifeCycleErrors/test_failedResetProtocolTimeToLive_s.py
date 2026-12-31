"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolLifeCycleErrors.failedResetProtocolTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetProtocolTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetProtocolTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetProtocolTimeToLive
    target = ProtocolTarget()