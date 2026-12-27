"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientOperationErrors.networkClientOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkClientOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkClientOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkClientOperationError
    target = NetworkClientTarget()
