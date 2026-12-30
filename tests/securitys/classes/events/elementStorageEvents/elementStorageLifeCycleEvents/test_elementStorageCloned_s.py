"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageLifeCycleEvents.elementStorageCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageCloned
    target = ElementStorageTarget()