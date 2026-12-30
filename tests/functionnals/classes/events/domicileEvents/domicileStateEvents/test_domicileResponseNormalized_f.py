"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileResponseNormalized import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileResponseNormalized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileResponseNormalized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileResponseNormalized
    target = DomicileTarget()