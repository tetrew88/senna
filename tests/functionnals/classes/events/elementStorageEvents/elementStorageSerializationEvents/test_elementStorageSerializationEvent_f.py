"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageSerializationEvents.elementStorageSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageSerializationEvent
    target = ElementStorageTarget()