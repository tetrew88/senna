"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.failedStartProtocolSearch import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStartProtocolSearch_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStartProtocolSearch

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStartProtocolSearch
    target = ProtocolTarget()