"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileAccessEvents.domicileInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileInspected
    target = DomicileTarget()