"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.failedUnlockProtocol import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockProtocol_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockProtocol

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockProtocol
    target = ProtocolTarget()