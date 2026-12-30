"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.domicileOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileOperationError
    target = DomicileTarget()