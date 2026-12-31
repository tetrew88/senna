"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStateEvents.protocolDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDisabled
    target = ProtocolTarget()