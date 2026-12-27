"""extra import"""
import unittest

"""core imports"""
from classes.events.classRegistryEvents.classRegistryOperationEvents.modClassRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_modClassRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModClassRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModClassRegistered
    target = ClassRegistryTarget()
