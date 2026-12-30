"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileAccessErrors.domicileAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileAccessError
    target = DomicileTarget()