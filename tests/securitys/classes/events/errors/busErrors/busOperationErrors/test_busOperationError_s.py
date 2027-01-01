"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busOperationErrors.busOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_busOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusOperationError
    target = BusTarget()
