"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageTagsEvents.messageTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageTagAdded
    target = MessageTarget()
