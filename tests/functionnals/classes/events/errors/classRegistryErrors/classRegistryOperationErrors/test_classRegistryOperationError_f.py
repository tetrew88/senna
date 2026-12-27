"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classRegistryErrors.classRegistryOperationErrors.classRegistryOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_classRegistryOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassRegistryOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassRegistryOperationError
    target = ClassRegistryTarget()
