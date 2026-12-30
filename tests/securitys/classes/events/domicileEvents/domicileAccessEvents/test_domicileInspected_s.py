"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileAccessEvents.domicileInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileInspected
    target = DomicileTarget()