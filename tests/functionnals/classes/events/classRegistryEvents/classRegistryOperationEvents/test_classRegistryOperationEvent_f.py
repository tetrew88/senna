"""extra import"""
import unittest

"""core imports"""
from classes.events.classRegistryEvents.classRegistryOperationEvents.classRegistryOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_classRegistryOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassRegistryOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassRegistryOperationEvent
    target = ClassRegistryTarget()
