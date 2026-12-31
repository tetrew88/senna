"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolAccessErrors.invalidProtocolChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidProtocolChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidProtocolChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidProtocolChecksum
    target = ProtocolTarget()