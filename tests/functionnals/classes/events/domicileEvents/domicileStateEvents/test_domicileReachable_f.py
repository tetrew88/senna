"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileReachable import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileReachable_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileReachable

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileReachable
    target = DomicileTarget()