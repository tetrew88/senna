"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.domicileNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileNotFound
    target = DomicileTarget()