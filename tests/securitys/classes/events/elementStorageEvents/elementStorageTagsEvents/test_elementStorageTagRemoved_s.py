"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageTagsEvents.elementStorageTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageTagRemoved
    target = ElementStorageTarget()