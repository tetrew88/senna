"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageTagsEvents.elementStorageTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageTagsEvent
    target = ElementStorageTarget()