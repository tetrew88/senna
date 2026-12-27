"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageTagsErrors.messageTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageTagsError
    target = MessageTarget()
