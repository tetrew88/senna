"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageTagsErrors.messageTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageTagsError
    target = MessageTarget()
