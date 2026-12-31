"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerNotConform
    target = ElementManagerTarget()