"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileLocked
    target = DomicileTarget()