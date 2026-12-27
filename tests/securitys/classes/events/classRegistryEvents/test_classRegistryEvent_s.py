"""extra import"""
import unittest

"""core imports"""
from classes.events.classRegistryEvents.classRegistryEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_classRegistryEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassRegistryEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassRegistryEvent
    target = ClassRegistryTarget()
