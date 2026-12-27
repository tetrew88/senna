"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentAttributeNotConform
    target = SystemComponentTarget()
