"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolMetadataErrors.failedUpdateProtocolDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProtocolDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProtocolDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProtocolDescription
    target = ProtocolTarget()