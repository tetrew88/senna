"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStorageEvents.domicileStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileStorageEvent
    target = DomicileTarget()