"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightTagsErrors.userRightTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightTagsError
    target = UserRightTarget()
