"""extra import"""
import unittest

"""core imports"""
from classes.events.classRegistryEvents.classRegistryOperationEvents.classRegistryOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_classRegistryOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassRegistryOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassRegistryOperationEvent
    target = ClassRegistryTarget()
