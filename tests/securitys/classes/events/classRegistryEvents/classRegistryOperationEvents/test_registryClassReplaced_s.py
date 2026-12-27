"""extra import"""
import unittest

"""core imports"""
from classes.events.classRegistryEvents.classRegistryOperationEvents.registryClassReplaced import *
from tests.commons.commonTargetEventTests_s import *

class Test_registryClassReplaced_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RegistryClassReplaced

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RegistryClassReplaced
    target = ClassRegistryTarget()
