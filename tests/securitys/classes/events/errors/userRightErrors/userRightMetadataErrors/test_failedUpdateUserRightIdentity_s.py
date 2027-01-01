"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightMetadataErrors.failedUpdateUserRightIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateUserRightIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateUserRightIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateUserRightIdentity
    target = UserRightTarget()
