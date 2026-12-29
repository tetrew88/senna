"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userMetadataErrors.failedUpdateUserSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateUserSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateUserSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateUserSourceName
    target = UserTarget()
