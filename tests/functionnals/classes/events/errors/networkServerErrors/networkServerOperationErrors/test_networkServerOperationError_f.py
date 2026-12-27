"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerOperationErrors.networkServerOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerOperationError
    target = NetworkServerTarget()
