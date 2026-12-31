"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStateEvents.protocolActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolActivated
    target = ProtocolTarget()