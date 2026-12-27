"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentAttributeNotConform
    target = SystemComponentTarget()
