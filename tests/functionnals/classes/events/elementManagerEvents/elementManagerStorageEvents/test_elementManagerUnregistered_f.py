"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStorageEvents.elementManagerUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerUnregistered
    target = ElementManagerTarget()