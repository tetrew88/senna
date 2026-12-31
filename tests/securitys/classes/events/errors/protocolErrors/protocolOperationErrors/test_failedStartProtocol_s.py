"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolOperationErrors.failedStartProtocol import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedStartProtocol_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedStartProtocol

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedStartProtocol
    target = ProtocolTarget()