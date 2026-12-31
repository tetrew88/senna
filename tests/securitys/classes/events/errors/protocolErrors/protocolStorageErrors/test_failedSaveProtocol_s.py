"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStorageErrors.failedSaveProtocol import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveProtocol_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveProtocol

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveProtocol
    target = ProtocolTarget()