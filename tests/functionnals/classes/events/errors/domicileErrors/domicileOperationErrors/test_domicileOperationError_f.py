"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.domicileOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileOperationError
    target = DomicileTarget()