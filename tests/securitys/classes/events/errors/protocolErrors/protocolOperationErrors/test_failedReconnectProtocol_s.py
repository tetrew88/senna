"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.failedReconnectProtocol import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedReconnectProtocol_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedReconnectProtocol

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedReconnectProtocol
    target = ProtocolTarget()