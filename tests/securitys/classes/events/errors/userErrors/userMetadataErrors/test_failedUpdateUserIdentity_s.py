"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userMetadataErrors.failedUpdateUserIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateUserIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateUserIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateUserIdentity
    target = UserTarget()
