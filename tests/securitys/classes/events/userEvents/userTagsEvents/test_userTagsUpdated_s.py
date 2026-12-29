"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userTagsEvents.userTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_userTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserTagsUpdated
    target = UserTarget()
