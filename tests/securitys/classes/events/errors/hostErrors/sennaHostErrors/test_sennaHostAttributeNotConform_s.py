"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostAttributeNotConform
    target = SennaHostTarget()
