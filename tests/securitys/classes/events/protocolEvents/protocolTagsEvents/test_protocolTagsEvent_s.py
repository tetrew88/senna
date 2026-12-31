"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolTagsEvents.protocolTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolTagsEvent
    target = ProtocolTarget()