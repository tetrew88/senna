"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userMetadataErrors.userMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMetadataError
    target = UserTarget()
