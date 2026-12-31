"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.failedStopProtocol import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStopProtocol_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStopProtocol

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStopProtocol
    target = ProtocolTarget()