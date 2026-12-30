"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.domicileStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileStateError
    target = DomicileTarget()