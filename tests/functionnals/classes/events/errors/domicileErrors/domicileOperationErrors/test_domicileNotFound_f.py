"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.domicileNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileNotFound
    target = DomicileTarget()