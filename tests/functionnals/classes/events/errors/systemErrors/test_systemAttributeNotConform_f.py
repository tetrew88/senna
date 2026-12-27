"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemAttributeNotConform
    target = SystemTarget()
