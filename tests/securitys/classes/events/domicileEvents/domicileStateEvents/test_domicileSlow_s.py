"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileSlow import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileSlow_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileSlow

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileSlow
    target = DomicileTarget()