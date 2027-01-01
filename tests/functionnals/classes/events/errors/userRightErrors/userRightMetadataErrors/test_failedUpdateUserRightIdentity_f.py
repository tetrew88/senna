"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightMetadataErrors.failedUpdateUserRightIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateUserRightIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateUserRightIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateUserRightIdentity
    target = UserRightTarget()
