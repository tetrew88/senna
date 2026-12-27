"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostAttributeNotConform
    target = SennaHostTarget()
