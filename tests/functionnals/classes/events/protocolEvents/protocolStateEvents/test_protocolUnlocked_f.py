"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStateEvents.protocolUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolUnlocked
    target = ProtocolTarget()