"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStorageEvents.domicileStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileStorageEvent
    target = DomicileTarget()