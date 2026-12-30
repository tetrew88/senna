"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileDiscovered import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileDiscovered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileDiscovered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileDiscovered
    target = DomicileTarget()