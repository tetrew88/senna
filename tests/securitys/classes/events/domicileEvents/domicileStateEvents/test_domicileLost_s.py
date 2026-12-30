"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileLost import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileLost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileLost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileLost
    target = DomicileTarget()