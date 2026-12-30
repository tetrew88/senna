"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageSerializationEvents.elementStorageSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageSerialized
    target = ElementStorageTarget()