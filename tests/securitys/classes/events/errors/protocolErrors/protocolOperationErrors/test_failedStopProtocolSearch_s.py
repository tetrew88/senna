"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.failedStopProtocolSearch import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStopProtocolSearch_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStopProtocolSearch

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStopProtocolSearch
    target = ProtocolTarget()