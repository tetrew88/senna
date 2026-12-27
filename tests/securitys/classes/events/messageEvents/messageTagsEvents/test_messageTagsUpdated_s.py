"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageTagsEvents.messageTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageTagsUpdated
    target = MessageTarget()
