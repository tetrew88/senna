"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageTagsEvents.messageTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageTagsEvent
    target = MessageTarget()
