"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageAccessEvents.elementStorageAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageAccessEvent
    target = ElementStorageTarget()