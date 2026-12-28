"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessAttributeNotConform
    target = SennaProcessTarget()
