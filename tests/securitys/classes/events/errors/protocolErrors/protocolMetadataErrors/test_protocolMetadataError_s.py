"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolMetadataErrors.protocolMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMetadataError
    target = ProtocolTarget()