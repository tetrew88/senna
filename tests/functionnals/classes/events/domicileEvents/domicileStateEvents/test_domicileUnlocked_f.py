"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileUnlocked
    target = DomicileTarget()