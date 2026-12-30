"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.domicileUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileUnlockedError
    target = DomicileTarget()