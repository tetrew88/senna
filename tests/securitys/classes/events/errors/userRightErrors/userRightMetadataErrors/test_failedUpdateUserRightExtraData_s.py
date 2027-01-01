"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightMetadataErrors.failedUpdateUserRightExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateUserRightExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateUserRightExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateUserRightExtraData
    target = UserRightTarget()
