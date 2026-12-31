"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolTagsEvents.protocolTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolTagsEvent
    target = ProtocolTarget()