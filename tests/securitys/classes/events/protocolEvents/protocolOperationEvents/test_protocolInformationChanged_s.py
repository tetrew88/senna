"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolInformationChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolInformationChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolInformationChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolInformationChanged
    target = ProtocolTarget()