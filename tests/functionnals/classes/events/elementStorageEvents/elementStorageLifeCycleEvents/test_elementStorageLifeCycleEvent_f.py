"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageLifeCycleEvents.elementStorageLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageLifeCycleEvent
    target = ElementStorageTarget()