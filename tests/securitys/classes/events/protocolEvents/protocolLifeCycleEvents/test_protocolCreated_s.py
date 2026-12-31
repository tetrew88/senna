"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolLifeCycleEvents.protocolCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolCreated
    target = ProtocolTarget()