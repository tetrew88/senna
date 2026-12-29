"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userMetadataErrors.failedUpdateUserDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateUserDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateUserDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateUserDescription
    target = UserTarget()
