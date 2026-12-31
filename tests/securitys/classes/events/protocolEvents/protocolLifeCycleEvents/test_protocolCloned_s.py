"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolLifeCycleEvents.protocolCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolCloned
    target = ProtocolTarget()