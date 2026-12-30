"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageAccessEvents.elementStorageInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementStorageInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementStorageInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementStorageInspected
    target = ElementStorageTarget()