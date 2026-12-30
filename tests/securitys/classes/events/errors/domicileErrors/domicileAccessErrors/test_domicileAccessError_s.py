"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileAccessErrors.domicileAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileAccessError
    target = DomicileTarget()