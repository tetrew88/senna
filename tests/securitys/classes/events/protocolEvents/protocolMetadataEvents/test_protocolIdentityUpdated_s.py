"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolMetadataEvents.protocolIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolIdentityUpdated
    target = ProtocolTarget()