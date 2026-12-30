"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageMetadataEvents.elementStorageMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageMetadataEvent
    target = ElementStorageTarget()