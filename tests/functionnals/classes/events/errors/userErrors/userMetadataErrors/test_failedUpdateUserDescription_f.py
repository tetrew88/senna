"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userMetadataErrors.failedUpdateUserDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateUserDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateUserDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateUserDescription
    target = UserTarget()
