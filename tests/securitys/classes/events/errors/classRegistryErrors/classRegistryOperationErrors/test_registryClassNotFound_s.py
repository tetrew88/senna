"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classRegistryErrors.classRegistryOperationErrors.registryClassNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_registryClassNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RegistryClassNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RegistryClassNotFound
    target = ClassRegistryTarget()
