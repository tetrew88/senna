"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStateEvents.protocolConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolConformityChecked
    target = ProtocolTarget()