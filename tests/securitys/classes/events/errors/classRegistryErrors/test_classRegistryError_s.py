"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classRegistryErrors.classRegistryError import *
from tests.commons.commonTargetEventTests_s import *

class Test_classRegistryError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassRegistryError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassRegistryError
    target = ClassRegistryTarget()
