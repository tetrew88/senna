"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageMetadataEvents.elementStorageMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageMetadataEvent
    target = ElementStorageTarget()