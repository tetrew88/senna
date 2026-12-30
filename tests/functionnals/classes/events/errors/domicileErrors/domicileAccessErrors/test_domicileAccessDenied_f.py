"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileAccessErrors.domicileAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileAccessDenied
    target = DomicileTarget()