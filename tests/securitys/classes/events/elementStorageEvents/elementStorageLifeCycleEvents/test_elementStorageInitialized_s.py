"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageLifeCycleEvents.elementStorageInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageInitialized
    target = ElementStorageTarget()