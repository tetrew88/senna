"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightMetadataErrors.failedUpdateUserRightSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateUserRightSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateUserRightSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateUserRightSourceName
    target = UserRightTarget()
