"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileAttributeNotConform
    target = DomicileTarget()