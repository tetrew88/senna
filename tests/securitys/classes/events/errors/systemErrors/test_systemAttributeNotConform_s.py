"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemAttributeNotConform
    target = SystemTarget()
