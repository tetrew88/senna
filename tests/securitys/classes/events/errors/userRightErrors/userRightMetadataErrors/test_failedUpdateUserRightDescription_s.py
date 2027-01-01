"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightMetadataErrors.failedUpdateUserRightDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateUserRightDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateUserRightDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateUserRightDescription
    target = UserRightTarget()
