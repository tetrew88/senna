"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolLifeCycleEvents.protocolTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolTimeToLiveUpdated
    target = ProtocolTarget()