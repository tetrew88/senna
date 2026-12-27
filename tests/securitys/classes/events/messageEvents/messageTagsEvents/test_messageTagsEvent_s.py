"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageTagsEvents.messageTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageTagsEvent
    target = MessageTarget()
