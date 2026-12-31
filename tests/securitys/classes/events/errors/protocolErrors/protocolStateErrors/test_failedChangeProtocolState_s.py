"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.failedChangeProtocolState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeProtocolState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeProtocolState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeProtocolState
    target = ProtocolTarget()