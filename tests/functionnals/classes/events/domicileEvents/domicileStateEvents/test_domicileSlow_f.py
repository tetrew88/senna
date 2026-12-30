"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileSlow import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileSlow_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileSlow

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileSlow
    target = DomicileTarget()