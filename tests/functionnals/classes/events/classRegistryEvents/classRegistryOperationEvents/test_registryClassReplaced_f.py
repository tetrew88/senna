"""extra import"""
import unittest

"""core imports"""
from classes.events.classRegistryEvents.classRegistryOperationEvents.registryClassReplaced import *
from tests.commons.commonTargetEventTests_f import *

class Test_registryClassReplaced_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RegistryClassReplaced

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RegistryClassReplaced
    target = ClassRegistryTarget()
