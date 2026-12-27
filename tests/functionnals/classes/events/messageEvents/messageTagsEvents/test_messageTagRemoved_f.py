"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageTagsEvents.messageTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageTagRemoved
    target = MessageTarget()
