"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolAccessErrors.failedCheckProtocolChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProtocolChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProtocolChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProtocolChecksum
    target = ProtocolTarget()