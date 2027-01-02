"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStateEvents.personStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_personStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonStateChanged
    target = PersonTarget()
