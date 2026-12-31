"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStateEvents.protocolConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolConformityChecked
    target = ProtocolTarget()