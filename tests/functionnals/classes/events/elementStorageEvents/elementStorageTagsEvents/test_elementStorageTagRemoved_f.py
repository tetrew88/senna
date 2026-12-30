"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageTagsEvents.elementStorageTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementStorageTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementStorageTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementStorageTagRemoved
    target = ElementStorageTarget()