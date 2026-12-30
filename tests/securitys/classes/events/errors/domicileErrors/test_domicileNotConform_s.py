"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileNotConform
    target = DomicileTarget()