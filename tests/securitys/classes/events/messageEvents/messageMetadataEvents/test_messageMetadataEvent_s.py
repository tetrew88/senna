"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageMetadataEvents.messageMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageMetadataEvent
    target = MessageTarget()
