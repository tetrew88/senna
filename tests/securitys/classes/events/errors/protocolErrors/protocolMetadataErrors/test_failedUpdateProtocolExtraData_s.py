"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolMetadataErrors.failedUpdateProtocolExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProtocolExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProtocolExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProtocolExtraData
    target = ProtocolTarget()