"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerOperationErrors.elementManagerOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerOperationError
    target = ElementManagerTarget()