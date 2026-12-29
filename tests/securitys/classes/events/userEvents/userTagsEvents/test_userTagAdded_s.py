"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userTagsEvents.userTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_userTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserTagAdded
    target = UserTarget()
