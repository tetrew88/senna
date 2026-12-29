"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userTagsErrors.userTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserTagsError
    target = UserTarget()
