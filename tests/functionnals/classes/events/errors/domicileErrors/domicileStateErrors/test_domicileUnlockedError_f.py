"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.domicileUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileUnlockedError
    target = DomicileTarget()