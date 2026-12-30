"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileAttributeNotConform
    target = DomicileTarget()