"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classRegistryErrors.classRegistryError import *
from tests.commons.commonTargetEventTests_f import *

class Test_classRegistryError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassRegistryError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassRegistryError
    target = ClassRegistryTarget()
