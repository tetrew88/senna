"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStorageEvents.elementManagerRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerRegistered
    target = ElementManagerTarget()