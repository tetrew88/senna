"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageComparisonEvents.elementStorageComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageComparisonEvent
    target = ElementStorageTarget()