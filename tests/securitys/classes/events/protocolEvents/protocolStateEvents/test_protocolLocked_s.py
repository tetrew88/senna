"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStateEvents.protocolLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolLocked
    target = ProtocolTarget()