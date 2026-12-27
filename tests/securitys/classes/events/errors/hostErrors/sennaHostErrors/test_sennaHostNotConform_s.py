"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostNotConform
    target = SennaHostTarget()
