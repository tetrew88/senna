"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userTagsEvents.userTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_userTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserTagAdded
    target = UserTarget()
