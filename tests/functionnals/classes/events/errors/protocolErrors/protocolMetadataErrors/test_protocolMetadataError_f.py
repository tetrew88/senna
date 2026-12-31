"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolMetadataErrors.protocolMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMetadataError
    target = ProtocolTarget()