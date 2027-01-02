"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.failedChangeUserPin import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeUserPin_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeUserPin

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeUserPin
    target = UserTarget()
