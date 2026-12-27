"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classRegistryErrors.classRegistryAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_classRegistryAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassRegistryAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassRegistryAttributeNotConform
    target = ClassRegistryTarget()
