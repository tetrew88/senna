"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStorageEvents.systemStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStorageEvent
    target = SystemTarget()
