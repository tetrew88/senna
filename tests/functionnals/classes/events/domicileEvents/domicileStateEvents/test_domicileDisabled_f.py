"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileDisabled
    target = DomicileTarget()