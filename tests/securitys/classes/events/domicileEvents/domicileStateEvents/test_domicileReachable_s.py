"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileReachable import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileReachable_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileReachable

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileReachable
    target = DomicileTarget()