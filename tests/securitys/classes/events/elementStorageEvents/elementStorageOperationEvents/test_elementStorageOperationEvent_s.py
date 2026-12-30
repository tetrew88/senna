"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageOperationEvents.elementStorageOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageOperationEvent
    target = ElementStorageTarget()