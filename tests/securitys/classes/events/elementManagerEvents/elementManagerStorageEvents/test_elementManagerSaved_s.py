"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStorageEvents.elementManagerSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerSaved
    target = ElementManagerTarget()