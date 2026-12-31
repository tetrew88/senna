"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStorageEvents.elementManagerLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerLoaded
    target = ElementManagerTarget()