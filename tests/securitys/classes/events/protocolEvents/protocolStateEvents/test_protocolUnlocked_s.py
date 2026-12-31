"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStateEvents.protocolUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolUnlocked
    target = ProtocolTarget()