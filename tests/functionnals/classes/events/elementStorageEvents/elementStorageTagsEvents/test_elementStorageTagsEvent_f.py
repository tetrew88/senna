"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageTagsEvents.elementStorageTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageTagsEvent
    target = ElementStorageTarget()