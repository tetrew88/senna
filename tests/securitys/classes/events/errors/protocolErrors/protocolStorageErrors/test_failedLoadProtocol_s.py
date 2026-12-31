"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStorageErrors.failedLoadProtocol import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadProtocol_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadProtocol

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadProtocol
    target = ProtocolTarget()