"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStorageEvents.elementManagerLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerLoaded
    target = ElementManagerTarget()