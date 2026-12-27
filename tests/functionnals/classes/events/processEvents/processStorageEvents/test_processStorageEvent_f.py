"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStorageEvents.processStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_processStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessStorageEvent
    target = ProcessTarget()
