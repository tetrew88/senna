"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolLifeCycleEvents.protocolInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolInitialized
    target = ProtocolTarget()