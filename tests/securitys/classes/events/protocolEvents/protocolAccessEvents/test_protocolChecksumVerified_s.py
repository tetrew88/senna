"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolAccessEvents.protocolChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolChecksumVerified
    target = ProtocolTarget()