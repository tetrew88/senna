"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileAccessErrors.domicileAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileAccessDenied
    target = DomicileTarget()