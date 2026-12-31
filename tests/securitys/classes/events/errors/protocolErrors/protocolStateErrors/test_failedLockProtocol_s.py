"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStateErrors.failedLockProtocol import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockProtocol_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockProtocol

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockProtocol
    target = ProtocolTarget()