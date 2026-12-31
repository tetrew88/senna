"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStorageEvents.elementManagerUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerUnregistered
    target = ElementManagerTarget()