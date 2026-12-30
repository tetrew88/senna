"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileLost import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileLost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileLost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileLost
    target = DomicileTarget()