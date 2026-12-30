"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileNotConform
    target = DomicileTarget()