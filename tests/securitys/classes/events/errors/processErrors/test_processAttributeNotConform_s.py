"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_processAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessAttributeNotConform
    target = ProcessTarget()
