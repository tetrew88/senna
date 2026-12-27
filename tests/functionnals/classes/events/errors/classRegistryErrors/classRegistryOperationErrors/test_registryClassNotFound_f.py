"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classRegistryErrors.classRegistryOperationErrors.registryClassNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_registryClassNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RegistryClassNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RegistryClassNotFound
    target = ClassRegistryTarget()
