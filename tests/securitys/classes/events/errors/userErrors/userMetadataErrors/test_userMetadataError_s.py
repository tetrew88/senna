"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userMetadataErrors.userMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMetadataError
    target = UserTarget()
