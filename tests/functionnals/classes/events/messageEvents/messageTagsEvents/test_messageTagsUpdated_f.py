"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageTagsEvents.messageTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageTagsUpdated
    target = MessageTarget()
