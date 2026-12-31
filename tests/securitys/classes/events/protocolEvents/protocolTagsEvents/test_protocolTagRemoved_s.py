"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolTagsEvents.protocolTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolTagRemoved
    target = ProtocolTarget()