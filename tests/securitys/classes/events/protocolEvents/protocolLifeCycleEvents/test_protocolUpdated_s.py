"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolLifeCycleEvents.protocolUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolUpdated
    target = ProtocolTarget()