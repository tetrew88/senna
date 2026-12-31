"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolMetadataErrors.failedUpdateProtocolIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProtocolIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProtocolIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProtocolIdentity
    target = ProtocolTarget()