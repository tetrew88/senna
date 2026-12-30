"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageOperationEvents.elementStorageOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageOperationEvent
    target = ElementStorageTarget()