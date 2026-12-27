"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classStorageEvents.classStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_classStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassStorageEvent
    target = MainClassTarget()
