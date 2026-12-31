"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerOperationErrors.elementManagerOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerOperationError
    target = ElementManagerTarget()