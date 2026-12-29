"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userMetadataErrors.failedUpdateUserIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateUserIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateUserIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateUserIdentity
    target = UserTarget()
