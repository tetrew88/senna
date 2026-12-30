"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileConformityChecked
    target = DomicileTarget()