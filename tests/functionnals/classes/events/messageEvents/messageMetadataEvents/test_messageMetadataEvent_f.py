"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageMetadataEvents.messageMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageMetadataEvent
    target = MessageTarget()
