"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolAccessErrors.invalidProtocolChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidProtocolChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidProtocolChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidProtocolChecksum
    target = ProtocolTarget()