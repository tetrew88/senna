"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolMetadataEvents.protocolDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDescriptionUpdated
    target = ProtocolTarget()