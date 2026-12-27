"""extra import"""
import unittest

"""core imports"""
from classes.events.classRegistryEvents.classRegistryEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_classRegistryEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassRegistryEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassRegistryEvent
    target = ClassRegistryTarget()
