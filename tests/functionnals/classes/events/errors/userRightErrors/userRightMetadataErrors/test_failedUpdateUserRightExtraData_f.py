"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightMetadataErrors.failedUpdateUserRightExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateUserRightExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateUserRightExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateUserRightExtraData
    target = UserRightTarget()
