"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileDiscovered import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileDiscovered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileDiscovered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileDiscovered
    target = DomicileTarget()