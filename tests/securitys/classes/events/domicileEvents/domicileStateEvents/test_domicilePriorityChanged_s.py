"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicilePriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicilePriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicilePriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicilePriorityChanged
    target = DomicileTarget()