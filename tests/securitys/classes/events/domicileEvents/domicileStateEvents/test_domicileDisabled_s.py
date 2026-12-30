"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileDisabled
    target = DomicileTarget()