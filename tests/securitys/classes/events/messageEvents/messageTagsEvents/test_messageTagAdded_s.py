"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageTagsEvents.messageTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageTagAdded
    target = MessageTarget()
