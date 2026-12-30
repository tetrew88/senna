"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageSerializationEvents.elementStorageDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageDeserialized
    target = ElementStorageTarget()