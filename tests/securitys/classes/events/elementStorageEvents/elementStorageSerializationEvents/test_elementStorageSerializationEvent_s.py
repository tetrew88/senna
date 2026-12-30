"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageSerializationEvents.elementStorageSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageSerializationEvent
    target = ElementStorageTarget()