"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userMetadataErrors.failedUpdateUserExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateUserExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateUserExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateUserExtraData
    target = UserTarget()
