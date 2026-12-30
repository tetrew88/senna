"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileStateChanged
    target = DomicileTarget()