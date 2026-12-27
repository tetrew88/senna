"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_processAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessAttributeNotConform
    target = ProcessTarget()
