"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.domicileReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileReadOnlyError
    target = DomicileTarget()