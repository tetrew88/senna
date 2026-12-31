"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolSearchStopped import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolSearchStopped_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolSearchStopped

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolSearchStopped
    target = ProtocolTarget()