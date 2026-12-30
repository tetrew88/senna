"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageSerializationEvents.elementStorageDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageDeserialized
    target = ElementStorageTarget()