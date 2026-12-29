"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.failedChangeUserCategory import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeUserCategory_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeUserCategory

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeUserCategory
    target = UserTarget()
