"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busOperationErrors.busOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_busOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BusOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BusOperationError
    target = BusTarget()
