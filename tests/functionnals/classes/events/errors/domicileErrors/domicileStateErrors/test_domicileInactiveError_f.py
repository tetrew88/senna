"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.domicileInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileInactiveError
    target = DomicileTarget()