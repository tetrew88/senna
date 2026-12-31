"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStorageEvents.elementManagerRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerRegistered
    target = ElementManagerTarget()