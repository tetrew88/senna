"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStorageEvents.elementStorageStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageStorageEvent
    target = ElementStorageTarget()