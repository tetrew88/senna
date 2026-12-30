"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicilePriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicilePriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicilePriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicilePriorityChanged
    target = DomicileTarget()