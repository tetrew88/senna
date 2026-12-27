"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStorageEvents.systemComponentStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentStorageEvent
    target = SystemComponentTarget()
