"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolLifeCycleEvents.protocolTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolTimeToLiveUpdated
    target = ProtocolTarget()