"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightMetadataErrors.userRightMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightMetadataError
    target = UserRightTarget()
