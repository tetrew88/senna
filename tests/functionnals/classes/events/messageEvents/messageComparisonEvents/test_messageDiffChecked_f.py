"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageComparisonEvents.messageDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageDiffChecked
    target = MessageTarget()
