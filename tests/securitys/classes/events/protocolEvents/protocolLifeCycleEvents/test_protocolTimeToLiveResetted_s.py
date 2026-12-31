"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolLifeCycleEvents.protocolTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolTimeToLiveResetted
    target = ProtocolTarget()