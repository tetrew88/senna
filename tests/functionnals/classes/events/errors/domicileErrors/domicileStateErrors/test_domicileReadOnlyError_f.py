"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.domicileReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileReadOnlyError
    target = DomicileTarget()