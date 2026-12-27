"""extra import"""
import unittest

"""core imports"""
from classes.events.classRegistryEvents.classRegistryOperationEvents.modClassUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_modClassUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModClassUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModClassUnregistered
    target = ClassRegistryTarget()
