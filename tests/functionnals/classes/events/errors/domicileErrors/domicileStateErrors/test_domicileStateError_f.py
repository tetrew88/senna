"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.domicileStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileStateError
    target = DomicileTarget()