"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageComparisonEvents.elementStorageComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageComparisonEvent
    target = ElementStorageTarget()