"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageStorageEvents.elementStorageLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageLoaded
    target = ElementStorageTarget()