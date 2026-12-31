"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolLifeCycleErrors.failedResetProtocolTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetProtocolTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetProtocolTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetProtocolTimeToLive
    target = ProtocolTarget()