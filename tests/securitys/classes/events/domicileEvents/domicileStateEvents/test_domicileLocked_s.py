"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileLocked
    target = DomicileTarget()