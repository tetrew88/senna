"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classRegistryErrors.classRegistryAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_classRegistryAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassRegistryAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassRegistryAttributeNotConform
    target = ClassRegistryTarget()
