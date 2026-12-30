"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStateEvents.elementStorageStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageStateEvent
    target = ElementStorageTarget()