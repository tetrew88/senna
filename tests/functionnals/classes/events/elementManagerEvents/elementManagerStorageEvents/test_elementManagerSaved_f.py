"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStorageEvents.elementManagerSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerSaved
    target = ElementManagerTarget()