"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userTagsErrors.userTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserTagsError
    target = UserTarget()
