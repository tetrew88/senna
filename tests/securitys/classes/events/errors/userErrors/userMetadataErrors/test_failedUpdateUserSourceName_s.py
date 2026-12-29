"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userMetadataErrors.failedUpdateUserSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateUserSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateUserSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateUserSourceName
    target = UserTarget()
