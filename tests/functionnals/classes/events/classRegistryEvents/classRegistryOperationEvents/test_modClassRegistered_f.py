"""extra import"""
import unittest

"""core imports"""
from classes.events.classRegistryEvents.classRegistryOperationEvents.modClassRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_modClassRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModClassRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModClassRegistered
    target = ClassRegistryTarget()
