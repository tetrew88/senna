"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileConformityChecked
    target = DomicileTarget()