"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolSearchStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolSearchStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolSearchStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolSearchStarted
    target = ProtocolTarget()