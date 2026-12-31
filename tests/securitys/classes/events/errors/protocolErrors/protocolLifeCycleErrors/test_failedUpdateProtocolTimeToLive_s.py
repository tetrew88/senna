"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolLifeCycleErrors.failedUpdateProtocolTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProtocolTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProtocolTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProtocolTimeToLive
    target = ProtocolTarget()