"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageTagsEvents.messageTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageTagRemoved
    target = MessageTarget()
