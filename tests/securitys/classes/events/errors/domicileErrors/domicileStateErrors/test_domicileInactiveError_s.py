"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.domicileInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileInactiveError
    target = DomicileTarget()