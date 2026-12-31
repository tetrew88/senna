"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStorageErrors.failedUnregisterProtocol import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterProtocol_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterProtocol

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterProtocol
    target = ProtocolTarget()