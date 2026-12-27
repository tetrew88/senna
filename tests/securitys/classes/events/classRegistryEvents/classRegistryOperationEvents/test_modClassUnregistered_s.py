"""extra import"""
import unittest

"""core imports"""
from classes.events.classRegistryEvents.classRegistryOperationEvents.modClassUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_modClassUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModClassUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModClassUnregistered
    target = ClassRegistryTarget()
