"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileError
    target = DomicileTarget()