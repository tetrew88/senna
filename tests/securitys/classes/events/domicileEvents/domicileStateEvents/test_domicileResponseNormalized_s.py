"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileResponseNormalized import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileResponseNormalized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileResponseNormalized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileResponseNormalized
    target = DomicileTarget()