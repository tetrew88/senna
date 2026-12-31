"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolMetadataErrors.failedUpdateProtocolExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProtocolExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProtocolExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProtocolExtraData
    target = ProtocolTarget()