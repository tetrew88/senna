"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.failedChangeUserCategory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeUserCategory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeUserCategory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeUserCategory
    target = UserTarget()
