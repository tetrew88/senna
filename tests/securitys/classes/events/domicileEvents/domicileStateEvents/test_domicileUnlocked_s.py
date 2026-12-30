"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileUnlocked
    target = DomicileTarget()