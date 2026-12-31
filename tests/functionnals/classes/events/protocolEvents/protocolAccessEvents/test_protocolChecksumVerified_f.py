"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolAccessEvents.protocolChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolChecksumVerified
    target = ProtocolTarget()