"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolMetadataErrors.failedUpdateProtocolSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProtocolSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProtocolSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProtocolSourceName
    target = ProtocolTarget()