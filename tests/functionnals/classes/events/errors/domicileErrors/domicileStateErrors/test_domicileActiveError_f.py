"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.domicileActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileActiveError
    target = DomicileTarget()