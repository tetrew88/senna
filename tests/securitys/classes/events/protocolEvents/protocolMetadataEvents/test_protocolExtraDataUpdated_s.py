"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolMetadataEvents.protocolExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolExtraDataUpdated
    target = ProtocolTarget()