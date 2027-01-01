"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightMetadataErrors.userRightMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightMetadataError
    target = UserRightTarget()
