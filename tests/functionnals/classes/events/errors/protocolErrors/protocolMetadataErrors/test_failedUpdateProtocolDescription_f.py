"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolMetadataErrors.failedUpdateProtocolDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProtocolDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProtocolDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProtocolDescription
    target = ProtocolTarget()