"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageTagsEvents.elementStorageTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageTagAdded
    target = ElementStorageTarget()