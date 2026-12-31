"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStorageErrors.failedRegisterProtocol import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterProtocol_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterProtocol

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterProtocol
    target = ProtocolTarget()