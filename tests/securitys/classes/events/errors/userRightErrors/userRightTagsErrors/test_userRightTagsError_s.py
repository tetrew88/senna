"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightTagsErrors.userRightTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightTagsError
    target = UserRightTarget()
