"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageComparisonEvents.messageDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageDiffChecked
    target = MessageTarget()
