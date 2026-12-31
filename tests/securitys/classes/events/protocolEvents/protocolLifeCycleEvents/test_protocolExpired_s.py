"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolLifeCycleEvents.protocolExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolExpired
    target = ProtocolTarget()