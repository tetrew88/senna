"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageSerializationEvents.elementStorageSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageSerialized
    target = ElementStorageTarget()