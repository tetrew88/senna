"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userTagsEvents.userTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_userTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserTagRemoved
    target = UserTarget()
