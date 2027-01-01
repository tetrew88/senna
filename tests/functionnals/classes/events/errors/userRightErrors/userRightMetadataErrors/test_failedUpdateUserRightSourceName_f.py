"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightMetadataErrors.failedUpdateUserRightSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateUserRightSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateUserRightSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateUserRightSourceName
    target = UserRightTarget()
