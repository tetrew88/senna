"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageEvent
    target = ElementStorageTarget()