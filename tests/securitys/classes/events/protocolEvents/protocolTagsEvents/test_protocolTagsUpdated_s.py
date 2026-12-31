"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolTagsEvents.protocolTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolTagsUpdated
    target = ProtocolTarget()