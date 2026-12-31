"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolAccessEvents.protocolInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolInspected
    target = ProtocolTarget()