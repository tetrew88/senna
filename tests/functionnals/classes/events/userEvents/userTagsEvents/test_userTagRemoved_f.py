"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userTagsEvents.userTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_userTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserTagRemoved
    target = UserTarget()
