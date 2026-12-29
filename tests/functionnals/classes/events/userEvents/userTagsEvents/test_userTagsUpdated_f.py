"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userTagsEvents.userTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_userTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserTagsUpdated
    target = UserTarget()
