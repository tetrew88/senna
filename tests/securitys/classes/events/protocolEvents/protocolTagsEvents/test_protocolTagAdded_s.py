"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolTagsEvents.protocolTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolTagAdded
    target = ProtocolTarget()