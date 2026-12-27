"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classRegistryErrors.classRegistryNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_classRegistryNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassRegistryNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassRegistryNotConform
    target = ClassRegistryTarget()
