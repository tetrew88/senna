"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageTagsEvents.elementStorageTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageTagAdded
    target = ElementStorageTarget()