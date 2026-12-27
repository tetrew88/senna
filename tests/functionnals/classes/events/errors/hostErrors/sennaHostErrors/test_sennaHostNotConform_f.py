"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostNotConform
    target = SennaHostTarget()
