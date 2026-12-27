"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientOperationErrors.networkClientOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkClientOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkClientOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkClientOperationError
    target = NetworkClientTarget()
