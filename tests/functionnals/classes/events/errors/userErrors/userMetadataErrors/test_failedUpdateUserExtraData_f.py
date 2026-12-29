"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userMetadataErrors.failedUpdateUserExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateUserExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateUserExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateUserExtraData
    target = UserTarget()
