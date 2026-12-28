"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessAttributeNotConform
    target = SennaProcessTarget()
