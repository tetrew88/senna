"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolMetadataErrors.failedUpdateProtocolIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProtocolIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProtocolIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProtocolIdentity
    target = ProtocolTarget()