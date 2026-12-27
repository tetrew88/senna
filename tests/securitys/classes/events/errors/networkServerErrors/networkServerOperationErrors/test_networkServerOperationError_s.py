"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerOperationErrors.networkServerOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerOperationError
    target = NetworkServerTarget()
