"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStorageEvents.elementManagerStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerStorageEvent
    target = ElementManagerTarget()