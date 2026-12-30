"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageLifeCycleEvents.elementStorageLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageLifeCycleEvent
    target = ElementStorageTarget()