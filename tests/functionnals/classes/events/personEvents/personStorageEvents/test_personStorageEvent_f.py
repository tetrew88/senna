"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStorageEvents.personStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonStorageEvent
    target = PersonTarget()
