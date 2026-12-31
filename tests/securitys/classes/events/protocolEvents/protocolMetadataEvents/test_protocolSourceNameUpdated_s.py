"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolMetadataEvents.protocolSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolSourceNameUpdated
    target = ProtocolTarget()