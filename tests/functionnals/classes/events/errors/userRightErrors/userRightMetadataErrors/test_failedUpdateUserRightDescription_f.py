"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightMetadataErrors.failedUpdateUserRightDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateUserRightDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateUserRightDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateUserRightDescription
    target = UserRightTarget()
